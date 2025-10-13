import json
from datetime import datetime, timedelta
import random

def format_time(dt):
    end_date = datetime(2025, 10, 9)
    days_ago = (end_date - dt).days
    if days_ago == 0:
        return dt.strftime("%I:%M %p").lower().lstrip('0')
    elif days_ago == 1:
        return "Yesterday"
    elif days_ago < 7:
        return dt.strftime("%A")
    else:
        return dt.strftime("%d/%m/%Y")

def get_category(dt):
    end_date = datetime(2025, 10, 9)
    days_ago = (end_date - dt).days
    if days_ago <= 1:
        return "today"
    elif days_ago <= 7:
        return "lastWeek"
    elif days_ago <= 30:
        return "thisMonth"
    else:
        return "older"

# All email data - comprehensive from Dec 2022 to Oct 2025
email_data = []

# October 2025 - Current week
email_data.append((datetime(2025, 10, 9, 17, 15), "vUWS Moodle", "VM", "New sign in to your Western Sydney University account", "Hi Amandeep Jandu, Your Western Sydney University account was just signed in...", True, False, "Hi Amandeep Jandu,\n\nYour Western Sydney University account was just signed in to from a new device.\n\n• Your account: 22031893@student.westernsydney.edu.au\n• Thursday, 09 October 2025, 05:15 PM\n• Device: Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15\n• IP: 203.10.105.23\n• Location: Parramatta, NSW\n\nIf this was you, then you don't need to do anything.\n\nIf you don't recognise this activity, please change your password immediately and contact IT support.\n\nStay secure,\nWSU IT Security Team"))

email_data.append((datetime(2025, 10, 9, 14, 45), "vUWS Moodle", "VM", "Assignment Submission Confirmed - INFO3002 Ethical Hacking", "Your assignment for INFO3002 has been successfully submitted...", False, False, "Hi Amandeep Jandu,\n\nYour assignment has been successfully submitted\!\n\n📚 Subject: INFO3002 - Ethical Hacking Principles and Practice\n📝 Assignment: Penetration Testing Lab Report\n⏰ Submission Time: Thursday, 09 October 2025, 02:45 PM\n✅ Status: Submitted on time\n\nYou will receive feedback within 10 business days.\n\nView your submission: https://vuws.westernsydney.edu.au\n\nGood luck\!\n\nWestern Sydney University\nvUWS Moodle System"))

email_data.append((datetime(2025, 10, 9, 11, 30), "Dr. Sarah Mitchell", "SM", "Feedback Available - COMP2027 Cyber Security", "I've reviewed your Security Architecture assignment and feedback is now available...", True, False, "Hi Amandeep,\n\nI've reviewed your Security Architecture Design assignment and feedback is now available on vUWS.\n\n📊 Grade: 85/100 (High Distinction)\n\nComments:\n\"Excellent work on the security architecture design. Your threat modeling was thorough and you demonstrated strong understanding of defense-in-depth principles. The network segmentation strategy was particularly well thought out. Consider expanding on the incident response procedures in future work. Overall, outstanding effort\!\"\n\n🔗 View detailed feedback: https://vuws.westernsydney.edu.au\n\nKeep up the great work\!\n\nDr. Sarah Mitchell\nSenior Lecturer, School of Computer Science\nWestern Sydney University"))

# Add more emails...
print(f"Total emails to generate: {len(email_data)}")

