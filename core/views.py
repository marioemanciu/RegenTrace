from django.shortcuts import render
from django.http import Http404, HttpResponse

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

