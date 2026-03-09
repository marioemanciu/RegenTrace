from django.shortcuts import render

# Create your views here.

from django.shortcuts import render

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
    return render(request, 'references/refs.html', {'sources': sources})


