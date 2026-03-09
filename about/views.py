from django.shortcuts import render

def about(request): 
    return render(request, 'about/about.html')

def about(request):
    authors = [  # Replace with your group!
        {'name': 'Emmanuel Atuns', 'role': 'Database', 'contributions': 'Trello, GitLab, Vegetables Page'},
        {'name': 'Mario Ciuciu', 'role': 'Scrum Master', 'contributions': 'Trello, GitLab, hidden treasure, Beef Page, Home Page, Request info page'},
        {'name': 'Chirag Sapakale', 'role': 'Frontend', 'contributions': 'Trello, GitLab, Dairy Page'},
        {'name': 'Ivanna Vereshchynska', 'role': 'Frontend', 'contributions': 'Trello, GitLab, Grains Page'},
        # Add all members alphabetically by surname
    ]
    authors.sort(key=lambda x: x['name'].split()[-1].lower())  # Auto-sort surnames
    return render(request, 'about/about.html', {'authors': authors})