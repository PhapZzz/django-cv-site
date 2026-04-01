from django.shortcuts import render

from django.shortcuts import render

def home(request):
    context = {
        "name": "Tran Phap",
        "title": "IT Student | Java Developer | React Learner",
        "about": "I am an IT student interested in backend development, software testing, and practical software systems. I have experience with Java Swing, MySQL, Python, React, and Django deployment.",
        "skills": [
            "Java", "Python", "Django", "React",
            "Spring Boot", "MySQL", "Git", "AWS CLI",
            "Java Swing", "Software Testing"
        ],
        "projects": [
            {
                "title": "Motorbike Store Management System",
                "desc": "A Java Swing + MySQL desktop application for managing products, invoices, warehouse, and suppliers."
            },
            {
                "title": "Python Socket Chat",
                "desc": "A Python-based client-server chat application using socket programming."
            },
            {
                "title": "Tour Management Testing Project",
                "desc": "A software testing project with defect reports, pairwise testing, and module validation."
            },
            {
                "title": "Django Deployment Project",
                "desc": "A Django project deployed to AWS staging environment using AWS CLI and SSH."
            }
        ],
        "email": "your_email@example.com",
        "github": "https://github.com/yourusername"
    }
    return render(request, "portfolio/index.html", context)
