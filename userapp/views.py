from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from userapp.models import UserModel, ComplaintModel, FeedbackModel
from complaint.blackchain import BlockChain
import os
import hashlib


# =========================
# USER AUTH
# =========================
def user_login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user = UserModel.objects.get(
                user_email=email,
                user_password=password
            )
            request.session['user_id'] = user.user_id
            messages.success(request, "Login successful.")
            return redirect("user_index")
        except UserModel.DoesNotExist:
            messages.error(request, "Invalid Email or Password")

    return render(request, 'main/home-userlogin.html')


def user_register(request):
    if request.method == "POST" and request.FILES.get('userphoto'):
        user_email = request.POST.get('email')

        if UserModel.objects.filter(user_email=user_email).exists():
            messages.error(request, "Email already exists.")
            return redirect('user_rigister')

        UserModel.objects.create(
            user_name=request.POST.get('username'),
            user_email=user_email,
            user_password=request.POST.get('password'),
            user_phone=request.POST.get('phonenumber'),
            user_city=request.POST.get('city'),
            user_pic=request.FILES.get('userphoto')
        )

        messages.success(request, "Registration successful.")
        return redirect('user_login')

    return render(request, 'main/home-user-register.html')


# =========================
# USER DASHBOARD
# =========================
def user_index(request):
    context = {
        'a': UserModel.objects.count(),
        'b': ComplaintModel.objects.count(),
        'c': FeedbackModel.objects.count(),
        'd': ComplaintModel.objects.filter(status='Pending').count()
    }
    return render(request, 'user/user-index.html', context)


# =========================
# USER PROFILE
# =========================
def user_profile(request):
    user = get_object_or_404(UserModel, user_id=request.session['user_id'])

    if request.method == "POST":
        user.user_name = request.POST.get('username1')
        user.user_email = request.POST.get('email')
        user.user_password = request.POST.get('password')
        user.user_phone = request.POST.get('phonenumber')
        user.user_city = request.POST.get('city')

        if request.FILES.get("userphoto"):
            user.user_pic = request.FILES.get("userphoto")

        user.save()
        messages.success(request, "Profile updated successfully.")
        return redirect('user_profile')

    return render(request, 'user/user-myprofile.html', {'j': user})


# =========================
# ADD COMPLAINT (BLOCKCHAIN)
# =========================
def add_complaint(request):
    user = get_object_or_404(UserModel, user_id=request.session['user_id'])

    if request.method == "POST" and request.FILES.get('evidence'):

        # ---------------- BASIC DATA ----------------
        suspect_name = request.POST.get('suspectname')
        complaint_type = request.POST.get('complainttype')
        evidence = request.FILES.get('evidence')
        approx_date = request.POST.get('aproxdate')
        occured_place = request.POST.get('place')

        # ---------------- EXTRA ENHANCED DATA ----------------
        incident_time = request.POST.get('incident_time')
        landmark = request.POST.get('landmark')
        evidence_type = request.POST.get('evidence_type')
        urgency_level = request.POST.get('urgency')          # FORM NAME
        suspect_known = request.POST.get('suspect_known')
        complaint_description = request.POST.get('description')

        # ---------------- CREATE COMPLAINT ----------------
        complaint = ComplaintModel.objects.create(
            suspect_name=suspect_name,
            Complaint_type=complaint_type,
            Evidence=evidence,
            Approx_date=approx_date,
            occured_place=occured_place,

            incident_time=incident_time,
            landmark=landmark,
            evidence_type=evidence_type,
            urgency_level=urgency_level,
            suspect_known=suspect_known,
            complaint_description=complaint_description,

            status="Pending",
            user=user
        )

        # ---------------- BLOCKCHAIN ----------------
        key = 'qazwsxedcrfvtgbyhn'

        complaint.suspect_block_chain = BlockChain(
            key, [suspect_name]
        ).block_hash

        complaint.Complaint_type_block_chain = BlockChain(
            key, [complaint_type]
        ).block_hash

        complaint.Approx_date_block_chain = BlockChain(
            key, [str(approx_date)]
        ).block_hash

        complaint.occured_place_block_chain = BlockChain(
            key, [occured_place]
        ).block_hash

        # Evidence hashing (SAFE WAY)
        with open(complaint.Evidence.path, 'rb') as f:
            evidence_data = f.read()

        complaint.Evidence_block_chain = BlockChain(
            key, [str(evidence_data)]
        ).block_hash

        complaint.save()

        # ---------------- CHAIN LINKING ----------------
        last_complaint = ComplaintModel.objects.exclude(
            current_complaint_hash=None
        ).order_by('-complaint_id').first()

        previous_hash = (
            last_complaint.current_complaint_hash
            if last_complaint else "0"
        )

        combined_data = (
            complaint.suspect_block_chain +
            complaint.Complaint_type_block_chain +
            complaint.Approx_date_block_chain +
            complaint.occured_place_block_chain +
            complaint.Evidence_block_chain
        )

        complaint.previous_complaint_hash = previous_hash
        complaint.current_complaint_hash = hashlib.sha256(
            (combined_data + previous_hash).encode()
        ).hexdigest()

        complaint.integrity_status = "VERIFIED"
        complaint.save()

        messages.success(request, "Complaint submitted successfully.")
        return redirect('user_index')

    return render(request, 'user/user-add-complaints.html')



# =========================
# VIEW COMPLAINTS
# =========================
def check_complaint(request):
    complaints = ComplaintModel.objects.filter(
        user_id=request.session['user_id']
    )
    return render(request, 'user/user-complaint-status.html', {'check': complaints})


def all_complaints(request):
    complaints = ComplaintModel.objects.filter(
        user_id=request.session['user_id']
    )
    return render(request, 'user/user-all-complaints.html', {'check': complaints})


# =========================
# FEEDBACK
# =========================
def user_feedback(request):
    user = get_object_or_404(UserModel, user_id=request.session['user_id'])

    if request.method == "POST":
        if not request.POST.get('a'):
            messages.error(request, "Please give a star rating.")
            return redirect('user_feedback')

        FeedbackModel.objects.create(
            star=request.POST.get('a'),
            comment=request.POST.get('comment'),
            user=user
        )

        messages.success(request, "Feedback submitted.")
        return redirect('user_index')

    return render(request, 'user/user-feedback.html')
