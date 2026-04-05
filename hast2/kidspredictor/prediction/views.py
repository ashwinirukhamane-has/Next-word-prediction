from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .predictor import predictor_instance

@csrf_exempt
def predict_next_words(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            text = data.get('text', '')
            tokens = text.split()
            if not tokens:
                predictions = ["I", "The", "Look"]
            else:
                predictions = predictor_instance.predict_next(text, num_suggestions=4)
            
            return JsonResponse({'predictions': predictions})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    return JsonResponse({'error': 'Only POST method is allowed'}, status=405)
