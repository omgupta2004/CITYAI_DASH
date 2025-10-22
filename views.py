import uuid
import os
from django.conf import settings
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .services.analyzer import MaterialAnalyzer

def home(request):
    return render(request, 'home.html')

def upload(request):
    if request.method == 'POST':
        file = request.FILES.get('file')
        if file and file.name.endswith('.xlsx'):
            file_id = uuid.uuid4().hex
            upload_dir = os.path.join(settings.MEDIA_ROOT, 'uploads')
            os.makedirs(upload_dir, exist_ok=True)
            file_path = os.path.join(upload_dir, f'{file_id}.xlsx')
            
            with open(file_path, 'wb+') as f:
                for chunk in file.chunks():
                    f.write(chunk)
            
            request.session['file_path'] = file_path
            request.session['file_id'] = file_id
            
            return redirect('dashboard')
    
    return redirect('home')

def dashboard(request):
    file_path = request.session.get('file_path')
    if not file_path:
        return redirect('home')
    return render(request, 'dashboard.html')

@require_http_methods(["GET"])
def api_ranges(request):
    file_path = request.session.get('file_path')
    if not file_path:
        return JsonResponse({'error': 'No file uploaded'}, status=400)
    
    try:
        current_sheet = request.session.get('current_sheet')
        analyzer = MaterialAnalyzer(file_path, sheet_name=current_sheet)
        result = analyzer.get_oxide_ranges()
        return JsonResponse(result)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@require_http_methods(["GET"])
def api_sheets(request):
    file_path = request.session.get('file_path')
    if not file_path:
        return JsonResponse({'error': 'No file uploaded'}, status=400)
    
    try:
        analyzer = MaterialAnalyzer(file_path)
        sheets = analyzer.get_sheet_names()
        current_sheet = request.session.get('current_sheet', sheets[0] if sheets else None)
        
        return JsonResponse({
            'sheets': sheets,
            'current': current_sheet
        })
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@require_http_methods(["POST"])
def api_select_sheet(request):
    import json
    file_path = request.session.get('file_path')
    if not file_path:
        return JsonResponse({'error': 'No file uploaded'}, status=400)
    
    try:
        data = json.loads(request.body)
        sheet_name = data.get('sheet')
        
        analyzer = MaterialAnalyzer(file_path)
        sheets = analyzer.get_sheet_names()
        
        if sheet_name not in sheets:
            return JsonResponse({'error': 'Invalid sheet'}, status=400)
        
        request.session['current_sheet'] = sheet_name
        return JsonResponse({'success': True, 'sheet': sheet_name})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@require_http_methods(["GET"])
def api_classify(request):
    file_path = request.session.get('file_path')
    if not file_path:
        return JsonResponse({'error': 'No file uploaded'}, status=400)
    
    try:
        current_sheet = request.session.get('current_sheet')
        analyzer = MaterialAnalyzer(file_path, sheet_name=current_sheet)
        result = analyzer.classify_material()
        return JsonResponse(result)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@require_http_methods(["POST"])
def api_remove(request):
    import json
    file_path = request.session.get('file_path')
    if not file_path:
        return JsonResponse({'error': 'No file uploaded'}, status=400)
    
    try:
        data = json.loads(request.body)
        exclude_list = data.get('exclude', [])
        
        current_sheet = request.session.get('current_sheet')
        analyzer = MaterialAnalyzer(file_path, sheet_name=current_sheet)
        result = analyzer.remove_oxides(exclude_list)
        
        # Store in session for renormalize
        request.session['excluded_oxides'] = result.get('excluded', [])
        request.session['remaining_oxides'] = result.get('remaining', [])
        
        return JsonResponse(result)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@require_http_methods(["POST"])
def api_renormalize(request):
    file_path = request.session.get('file_path')
    remaining = request.session.get('remaining_oxides', [])
    
    if not file_path:
        return JsonResponse({'error': 'No file uploaded'}, status=400)
    
    if not remaining:
        return JsonResponse({'error': 'Please remove oxides first'}, status=400)
    
    try:
        current_sheet = request.session.get('current_sheet')
        analyzer = MaterialAnalyzer(file_path, sheet_name=current_sheet)
        result = analyzer.renormalize_data(remaining)
        
        return JsonResponse(result)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@require_http_methods(["GET"])
def api_columns(request):
    file_path = request.session.get('file_path')
    if not file_path:
        return JsonResponse({'error': 'No file uploaded'}, status=400)
    
    try:
        current_sheet = request.session.get('current_sheet')
        analyzer = MaterialAnalyzer(file_path, sheet_name=current_sheet)
        columns = analyzer.get_oxide_columns()
        
        return JsonResponse({'columns': columns})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@require_http_methods(["POST"])
def api_xyplot(request):
    import json
    file_path = request.session.get('file_path')
    if not file_path:
        return JsonResponse({'error': 'No file uploaded'}, status=400)
    
    try:
        data = json.loads(request.body)
        sheet1 = data.get('sheet1')
        col1 = data.get('col1')
        sheet2 = data.get('sheet2')
        col2 = data.get('col2')
        
        if not all([sheet1, col1, sheet2, col2]):
            return JsonResponse({'error': 'Missing parameters'}, status=400)
        
        analyzer = MaterialAnalyzer(file_path)
        result = analyzer.create_xy_plot(sheet1, col1, sheet2, col2)
        
        return JsonResponse(result)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@require_http_methods(["GET"])
def api_mno(request):
    file_path = request.session.get('file_path')
    if not file_path:
        return JsonResponse({'error': 'No file uploaded'}, status=400)
    
    try:
        current_sheet = request.session.get('current_sheet')
        analyzer = MaterialAnalyzer(file_path, sheet_name=current_sheet)
        result = analyzer.analyze_mno_correlations()
        
        return JsonResponse(result)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@require_http_methods(["POST"])
def api_insights(request):
    import json
    file_path = request.session.get('file_path')
    if not file_path:
        return JsonResponse({'error': 'No file uploaded'}, status=400)
    
    try:
        data = json.loads(request.body)
        question = data.get('question', '').strip()
        
        if not question:
            return JsonResponse({'error': 'Please enter a question'}, status=400)
        
        current_sheet = request.session.get('current_sheet')
        analyzer = MaterialAnalyzer(file_path, sheet_name=current_sheet)
        result = analyzer.ask_ai_insights(question)
        
        return JsonResponse(result)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
