# recommendation/rules.py

def recommend_from_text(text):
    text = text.lower()

    response = {
        "complaint_type": "General Complaint",
        "evidence": "Any supporting documents",
        "urgency": "Low",
        "suspect_known": "Unknown",
        "tips": []
    }

    # 🔴 Theft / Robbery
    if any(word in text for word in ['stolen', 'theft', 'robbery', 'snatched']):
        response.update({
            "complaint_type": "Theft",
            "evidence": "Photos, CCTV footage, bills",
            "urgency": "High",
            "suspect_known": "No"
        })
        response["tips"].append("Mention exact time and place")

    # 🔴 Assault / Violence
    elif any(word in text for word in ['hit', 'attack', 'assault', 'fight']):
        response.update({
            "complaint_type": "Physical Assault",
            "evidence": "Medical report, witness statements",
            "urgency": "High",
            "suspect_known": "Yes"
        })
        response["tips"].append("Seek medical help immediately")

    # 🔴 Online Fraud
    elif any(word in text for word in ['fraud', 'scam', 'online', 'otp', 'payment']):
        response.update({
            "complaint_type": "Cyber Crime",
            "evidence": "Screenshots, transaction IDs",
            "urgency": "Medium",
            "suspect_known": "Unknown"
        })
        response["tips"].append("Do not delete chats or messages")

    # 🟡 Missing Person
    elif 'missing' in text:
        response.update({
            "complaint_type": "Missing Person",
            "evidence": "Recent photo, last known location",
            "urgency": "High"
        })

    return response
