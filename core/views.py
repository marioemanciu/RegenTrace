from django.shortcuts import render
from django.http import Http404, HttpResponse
import random

def request_info(request):
    if request.method == 'POST':
        return render(request, 'core/request.html', {'sent': True})
    return render(request, 'core/request.html')

def references(request):
    sources = [
        "A132. (2026). RegenTrace project code. GitLab: https://gitlab.computing.dcu.ie/mario.ciuciu2/2026-csc1025-group-project",
        "Climate-KIC. (2025). Carbon farming in Ireland: Regenerative blueprint. https://www.climate-kic.org/news/carbon-farming-ireland-regenerative-agriculture/ [web:139].",  # Irish holistic (beef/dairy/tillage)
        "Django Software Foundation. (2026). Django documentation. https://docs.djangoproject.com/",
        "Fernwood Eco. (2021). Regenerative farming in Ireland: Farmer's perspective. https://www.fernwood.eco/journal/regenerative-farming-in-ireland--a-farmers-perspective [web:135].",  # Irish rotational grazing (beef/dairy)
        "John McHugh Farm. (2026). Irish dairy farmer regenerative switch. Secad Case Study. https://www.secad.ie/case-studies/meet-the-irish-dairy-farmer-who-made-the-switch-to-regenerative-agriculture/ [web:136].",  # Irish dairy regen
        "Subframe. (2025). Farm website design examples. https://www.subframe.com/tips/farm-website-design-examples [web:3].",
        "Teagasc. (2025). Irish crop production foresight: Rotation benefits. https://teagasc.ie/wp-content/uploads/2025/05/Foresight-Crops-Background-Paper-final-1.pdf [web:142].",  # Irish grains/veg rotation
        "UCC Research. (2024). Irish crop rotation economics & environment. https://research.ucc.ie/en/publications/assessing-crop-production-and-rotation-economically-environmental/ [web:140].",  # Irish veg/grains
    ]
    return render(request, 'core/references.html', {'sources': sources})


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
