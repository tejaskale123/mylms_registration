from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Organization, Institute


# ===============================
# ORGANIZATION PAGE
# ===============================
def registration(request):

    if request.method == "POST":

        name = request.POST.get("name", "").strip()
        reg_no = request.POST.get("registration_number", "").strip()
        email = request.POST.get("email", "").strip()
        address1 = request.POST.get("address1", "").strip()
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "").strip()

        # Required validation
        if not name or not reg_no or not email or not address1 or not username or not password:
            messages.error(request, "Please fill all required fields!")
            return redirect("registration")

        # Username validation
        if not username.isalnum():
            messages.error(request, "Username must contain only letters and numbers!")
            return redirect("registration")

        Organization.objects.create(
            name=name,
            registration_number=reg_no,
            email=email,
            address1=address1,
            address2=request.POST.get("address2"),
            username=username,
            password=password,
            is_active=True if request.POST.get("is_active") == "1" else False
        )

        messages.success(request, "Organization Registered Successfully!")
        return redirect("registration")

    return render(request, "organization.html")


# ===============================
# INSTITUTE PAGE
# ===============================
def institute_page(request):

    if request.method == "POST":

        org_id = request.POST.get("organization", "").strip()
        name = request.POST.get("name", "").strip()
        username = request.POST.get("username", "").strip()
        mobile = request.POST.get("mobile", "").strip()
        email = request.POST.get("email", "").strip()
        address1 = request.POST.get("address1", "").strip()
        city = request.POST.get("city", "").strip()

        # Required validation
        if not org_id or not name or not username or not mobile or not email or not address1 or not city:
            messages.error(request, "Please fill all required fields!")
            return redirect("institute_page")

        # Mobile validation
        if not mobile.isdigit():
            messages.error(request, "Mobile must contain only digits!")
            return redirect("institute_page")

        Institute.objects.create(
            organization_id=org_id,
            name=name,
            username=username,
            aicte_code=request.POST.get("aicte_code"),
            phone=request.POST.get("phone"),
            mobile=mobile,
            email=email,
            address1=address1,
            address2=request.POST.get("address2"),
            city=city,
            district=request.POST.get("district"),
            pincode=request.POST.get("pincode"),
            is_active=True if request.POST.get("is_active") == "1" else False
        )

        messages.success(request, "Institute Registered Successfully!")
        return redirect("institute_page")

    organizations = Organization.objects.all()
    return render(request, "institute.html", {"organizations": organizations})