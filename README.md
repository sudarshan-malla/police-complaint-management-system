NyayaSetu — Police Complaint Management System Using Blockchain Technology
NyayaSetu (Justice Bridge) is a Django-based e-Governance web application designed to digitize, secure, and bring transparency to police complaint and FIR/NCR registration. By combining cryptographic SHA-256 hashing with a linked-block data structure, the platform prevents record tampering, eliminates single points of failure, and provides citizens with verifiable, timestamped proof of complaint submission.
---
📋 Table of Contents
Overview & Problem Statement
Key Features
System Architecture & Blockchain Logic
Tech Stack
Project Structure
Database Schema
Installation & Setup
Usage & Stakeholder Workflows
Future Enhancements
Team Members
---
🔍 Overview & Problem Statement
Traditional police complaint management systems suffer from centralized database vulnerabilities, manual handwritten processes, lack of independent proof for complainants, and bureaucratic delays.
NyayaSetu bridges the gap between citizens and law enforcement by:
Replacing mandatory in-person visits with a 24/7 online portal for filing cognizable and non-cognizable complaints.
Hashing complaint attributes using SHA-256 and chaining records via previous block hashes (`previous_complaint_hash` $\rightarrow$ `current_complaint_hash`) so any unauthorized database alteration breaks the chain and is immediately flagged.
Providing law enforcement with a dedicated verification desk to validate blockchain hashes against portal records before moving cases into active investigation.
---
✨ Key Features
Citizen Portal (`userapp`)
24/7 Online Registration & Filing: Citizens can register accounts with ID verification details and lodge complaints remotely with suspect info, incident date/time, location, urgency level, and supporting evidence (`PDF`, `JPG`, `PNG`).
Real-Time Complaint Tracking: Track grievance status live across stages (`Pending`, `Received`, `In Process`, `Completed`) and view uploaded evidence.
Citizen Dashboard & Feedback: Monitor filed records, manage profile credentials, and submit portal feedback.
Police Officer Portal (`policeapp`)
Operational Overview Dashboard: View real-time metrics for pending complaints, active investigations, registered citizens, and public feedback.
Immutable Record Verification Desk: Compare live portal record fields against stored ledger hashes (Suspect Identity, Complaint Category, Temporal Timestamp, Geo-Location, and Evidence Metadata) to verify data integrity (`VERIFIED` / `UNVERIFIED`) before accepting or discarding a case.
Case Investigation Management: Manage active investigations, inspect case details, and update statuses through resolution.
Cryptographic Integrity (`complaint/blockchain.py`)
SHA-256 Hashing & Block Chaining: Every complaint generates a cryptographic digest linked to the hash of the preceding record, simulating an immutable ledger and ensuring tamper detection.
---
⚙️ System Architecture & Blockchain Logic
Submission & Hashing: When a citizen submits a complaint, the backend captures the incident details and evidence metadata.
Block Creation (`BlockChain` class): `complaint/blockchain.py` concatenates the complaint attributes with the `previous_block_hash` and computes a SHA-256 `block_hash`:
```python
   import hashlib

   class BlockChain:
       def __init__(self, previous_block_hash, data_list):
           self.previous_block_hash = previous_block_hash
           self.data_list = data_list
           self.block_data = "-".join(data_list) + "-" + previous_block_hash
           self.block_hash = hashlib.sha256(self.block_data.encode()).hexdigest()
   ```
Verification: During police review, the system validates `current_complaint_hash` and `previous_complaint_hash` alongside field-level hashes to confirm no unauthorized edits occurred in the database.
---
🛠️ Tech Stack
Layer	Technologies
Backend Framework	Python 3.10, Django
Frontend	HTML5, CSS3, Bootstrap, JavaScript
Database	MySQL (via XAMPP/WAMP & phpMyAdmin) / SQLite3 (`db.sqlite3`)
Security & Ledger	Python `hashlib` (SHA-256), Custom Linked-Block Chain Logic, Django Auth
Development Tools	Visual Studio Code, Rational Rose
---
📁 Project Structure
```text
police-complaint-management-system/
├── assets/                 # Static assets (CSS, JS, UI images)
├── complaint/              # Core Django project settings, URLs, & blockchain.py
├── mainapp/                # Landing pages, portal info, & helpdesk views
├── media/                  # Uploaded citizen IDs and complaint evidence files
├── policeapp/              # Police dashboard, verification desk, & case management
├── recommendation/         # Case routing / recommendation module
├── userapp/                # Citizen registration, login, dashboard, & complaint filing
├── db.sqlite3              # Default SQLite database (for quick local setup)
└── manage.py               # Django management CLI utility
```
---
🗄️ Database Schema
The application database (`complaint`) consists of standard Django authentication/session tables alongside three core application tables:
`user_details`: Stores registered citizen profiles, contact info, residential city, and identification photos.
`user_complaints`: Stores complaint metadata (`complaint_id`, `suspect_name`, `Complaint_type`, `Approx_date`, `occured_place`, `incident_time`, `landmark`, `evidence_type`, `status`), field-level hashes (`Approx_date_block_chain`, `Complaint_type_block_chain`, `occured_place_block_chain`, `suspect_block_chain`), chain links (`previous_complaint_hash`, `current_complaint_hash`), and `integrity_status`.
`user_comments`: Stores citizen feedback and portal reviews.
---
🚀 Installation & Setup
Prerequisites
Python 3.10+
pip & virtualenv
(Optional) XAMPP / WAMP Server with MySQL if switching from SQLite3 to MySQL
Local Setup Steps
Clone the repository
```bash
   git clone https://github.com/sudarshan-malla/police-complaint-management-system.git
   cd police-complaint-management-system
   ```
Create and activate a virtual environment
```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```
Install dependencies
```bash
   pip install django pillow mysqlclient
   ```
(If a `requirements.txt` is present in your environment, run `pip install -r requirements.txt` instead.)
Configure the Database
Option A (Default SQLite): Ready to run out of the box with `db.sqlite3`.
Option B (MySQL via XAMPP/WAMP): Create a database named `complaint` in phpMyAdmin and update the `DATABASES` configuration in `complaint/settings.py`.
Apply migrations
```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
Run the development server
```bash
   python manage.py runserver
   ```
Access the portal in your browser at `http://127.0.0.1:8000/`.
---
🔄 Usage & Stakeholder Workflows
Citizen Registration & Login: Create an account via Citizen Registration with valid identity details and log in to the Citizen Dashboard.
File a Grievance: Navigate to Complaints $\rightarrow$ File a Complaint, enter suspect, date/time, and location details, attach primary evidence, and submit.
Police Verification: Log in via Police Login to open the Complaint Verification Desk, inspect the Immutable Record Verification hashes against portal data, and click Verify Case.
Investigation & Closure: Track active cases under Case Investigation Management and mark resolved cases as Complete, updating the citizen's live tracker.
---
🔮 Future Enhancements
AI/ML Auto-Categorization: Automatically classify complaint severity/type and detect crime hotspots and patterns.
Distributed Ledger & IPFS Integration: Migrate from simulated database block chaining to a full permissioned blockchain network (e.g., Hyperledger / Ethereum PoS) paired with IPFS for decentralized evidence storage.
Automated Magistrate Escalation: Trigger automated email escalations to the District Magistrate if no police action is logged within 14 days.
CCTNS Interoperability: Integrate with national crime databases for unified cross-state record verification.

> *Developed as an academic capstone project demonstrating cryptographic tamper-detection and digital transparency in e-Governance law enforcement workflows.*
