from django.shortcuts import render
from django.http import Http404, HttpResponse
import random

def request_info(request):
    if request.method == 'POST':
        return render(request, 'core/request.html', {'sent': True})
    return render(request, 'core/request.html')

def references(request):
    return render(request, 'core/references.html')

def treasure(request, a, b, c):
    # Fun: e.g., "Carbon score: {}" % (int(a)*2 + int(b) + len(c))
    score = len(a) * int(b or 0) + len(c)
    return HttpResponse(f"RegenTreasure: Inputs {a}/{b}/{c} → Score: {score} (soil* yield + health)")

def page_not_found(request, exception):
    return render(request, 'core/404.html', status=404)

def hidden_treasure(request, a, b, c):
    # alphanumeric only, no negatives
    if not (a.isalnum() and b.isalnum() and c.isalnum()):
        return HttpResponse("Invalid characters. Use letters/numbers only.", status=400)
    
    # idea: Generate a "treasure message" based on inputs
    # Convert to numbers if possible, else random creativity
    nums = []
    for x in [a, b, c]:
        try:
            nums.append(int(x))
        except ValueError:
            nums.append(ord(x[0]))  # First char ASCII value
    
    total = sum(nums)
    fortunes = [
        "🌟 Great fortune awaits!",
        "💎 Hidden riches nearby!",
        "🗺️ Adventure calls!",
        "⚡ Unexpected luck!",
        "🌈 Treasure discovered!",
    ]
    message = random.choice(fortunes)
    
    context = {
        'a': a, 'b': b, 'c': c,
        'total': total,
        'message': message,
    }
    return render(request, 'core/hidden_treasure.html', context)
