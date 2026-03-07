from django.shortcuts import render

# Create your views here.
def request_info(request):
    if request.method == 'POST':
        topic = request.POST.get('topic')
        name = request.POST.get('name')
        email = request.POST.get('email')
        details = request.POST.get('details')

        context = {
            'topic': topic,
            'name': name,
            'email': email,
            'details': details,
        }
        return render(request, 'requestinfo/thank_you.html', context)

    return render(request, 'requestinfo/request_info_form.html')