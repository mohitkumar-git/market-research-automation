from django.shortcuts import render
import requests
from django.shortcuts import render
from .models import CompanyAudit

def audit_view(request):
    if request.method == "POST":
        url = request.POST.get('url')
        name = request.POST.get('name')
        
        try:
            response = requests.get(url, timeout=5)
            status_result = "Active (200 OK)" if response.status_code == 200 else f"Issue ({response.status_code})"
        except:
            status_result = "Site Down/Error"

        CompanyAudit.objects.create(company_name=name, website_url=url, status=status_result)

    history = CompanyAudit.objects.all().order_by('-last_checked')
    return render(request, 'audit.html', {'history': history})
from django.http import HttpResponse
from openpyxl import Workbook

def export_to_excel(request):
    # 1. Create a new Excel Workbook
    wb = Workbook()
    ws = wb.active
    ws.title = "Market Research Audit"

    # 2. Add the Headers (Top Row)
    headers = ['Company Name', 'Website URL', 'Status', 'Date Checked']
    ws.append(headers)

    # 3. Add the Data from the Database
    data = CompanyAudit.objects.all().order_by('-last_checked')
    for item in data:
        ws.append([item.company_name, item.website_url, item.status, item.last_checked.strftime("%Y-%m-%d %H:%M")])

    # 4. Prepare the Response for Browser Download
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=Market_Research_Report.xlsx'
    
    wb.save(response)
    return response
from django.db.models import Q # Import Q for complex searching

def audit_view(request):
    # --- Existing POST logic for adding new companies ---
    if request.method == "POST":
        url = request.POST.get('url')
        name = request.POST.get('name')
        try:
            response = requests.get(url, timeout=5)
            status_result = "Active (200 OK)" if response.status_code == 200 else f"Issue ({response.status_code})"
        except:
            status_result = "Site Down/Error"
        CompanyAudit.objects.create(company_name=name, website_url=url, status=status_result)

    # --- NEW Search Logic ---
    query = request.GET.get('q') # Get the search term from the URL
    if query:
        # Search by name OR by URL
        history = CompanyAudit.objects.filter(
            Q(company_name__icontains=query) | Q(website_url__icontains=query)
        ).order_by('-last_checked')
    else:
        history = CompanyAudit.objects.all().order_by('-last_checked')

    return render(request, 'audit.html', {'history': history, 'query': query})