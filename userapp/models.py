from django.db import models


# ==========================
# USER MODEL
# ==========================
class UserModel(models.Model):
    user_id = models.AutoField(primary_key=True)

    user_name = models.CharField(
        max_length=500,
        help_text="Full name of the user"
    )
    user_email = models.CharField(max_length=255, unique=True, help_text="User email address")
    user_password = models.CharField(
        max_length=800,
        help_text="Encrypted user password"
    )
    user_phone = models.CharField(
        max_length=100,
        help_text="User phone number"
    )
    user_city = models.CharField(
        max_length=300,
        help_text="City of residence"
    )
    user_pic = models.ImageField(
        upload_to='uploads/',
        max_length=300,
        help_text="Profile picture"
    )

    class Meta:
        db_table = 'user_details'

    def __str__(self):
        return self.user_name


# ==========================
# COMPLAINT MODEL
# ==========================
class ComplaintModel(models.Model):
    complaint_id = models.AutoField(primary_key=True)

    # Complaint details
    suspect_name = models.CharField(
        max_length=500,
        help_text="Suspect name"
    )
    Complaint_type = models.CharField(
        max_length=30,
        help_text="Type of complaint"
    )
    Evidence = models.FileField(
        upload_to='uploads/',
        max_length=500,
        null=True,
        blank=True,
        help_text="Uploaded evidence file"
    )
    Approx_date = models.DateField(
        help_text="Approximate date of incident"
    )
    occured_place = models.CharField(
        max_length=100,
        help_text="Place where incident occurred"
    )
    # ===== ENHANCED COMPLAINT DETAILS =====

    complaint_description = models.TextField(
        null=True,
        blank=True,
        help_text="Detailed description of the incident"
    )

    incident_time = models.TimeField(
        null=True,
        blank=True,
        help_text="Approximate time of incident"
    )

    landmark = models.CharField(
        max_length=200,
        null=True,
        blank=True,
        help_text="Nearby landmark or area"
    )

    evidence_type = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        help_text="Image / Video / Audio / Document"
    )

    urgency_level = models.CharField(
        max_length=20,
        default="Medium",
        help_text="Low / Medium / High"
    )

    suspect_known = models.CharField(
        max_length=10,
        default="Yes",
        help_text="Is suspect known? Yes / No"
    )


    # System fields
    complaint_date = models.DateTimeField(
        auto_now_add=True
    )
    status = models.CharField(
        max_length=20,
        default='Received',
        help_text="Complaint processing status"
    )

    # Blockchain hash fields (existing logic)
    suspect_block_chain = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )
    Complaint_type_block_chain = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )
    Approx_date_block_chain = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )
    occured_place_block_chain = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )
    Evidence_block_chain = models.CharField(
        max_length=500,
        null=True,
        blank=True
    )

    # Blockchain chaining (NEW – Phase 2)
    previous_complaint_hash = models.CharField(
        max_length=256,
        null=True,
        blank=True,
        help_text="Hash of previous complaint block"
    )
    current_complaint_hash = models.CharField(
        max_length=256,
        null=True,
        blank=True,
        help_text="Hash of current complaint block"
    )
    integrity_status = models.CharField(
        max_length=20,
        default="UNVERIFIED",
        help_text="Integrity verification status"
    )

    # Case handling
    Case_fill_as = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        help_text="FIR / NCR / Closed"
    )
    Discard_reason = models.CharField(
        max_length=500,
        null=True,
        blank=True,
        help_text="Reason for discarding complaint"
    )

    # Relations
    user = models.ForeignKey(
        UserModel,
        on_delete=models.CASCADE,
        null=True
    )

    class Meta:
        db_table = 'user_complaints'
        ordering = ['-complaint_date']

    def __str__(self):
        return f"Complaint #{self.complaint_id}"


# ==========================
# FEEDBACK MODEL
# ==========================
class FeedbackModel(models.Model):
    feedback_id = models.AutoField(primary_key=True)

    star = models.IntegerField(
        help_text="Star rating"
    )
    comment = models.CharField(
        max_length=500,
        help_text="User feedback comment"
    )
    user = models.ForeignKey(
        UserModel,
        on_delete=models.CASCADE,
        null=True
    )

    class Meta:
        db_table = 'user_comments'

    def __str__(self):
        return f"Feedback {self.star}★"
