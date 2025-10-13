import json
from datetime import datetime

def ft(dt):
    end = datetime(2025, 10, 9)
    d = (end - dt).days
    return dt.strftime("%I:%M %p").lower().lstrip('0') if d == 0 else ("Yesterday" if d == 1 else (dt.strftime("%A") if d < 7 else dt.strftime("%d/%m/%Y")))

def gc(dt):
    d = (datetime(2025, 10, 9) - dt).days
    return "today" if d <= 1 else ("lastWeek" if d <= 7 else ("thisMonth" if d <= 30 else "older"))

emails = []
data = [
    # Oct 2025 - Week 1
    (datetime(2025, 10, 9, 17, 15), "vUWS Moodle", "VM", "New sign in to your Western Sydney University account", "Hi Amandeep Jandu, Your Western Sydney University account was just signed in...", True, False),
    (datetime(2025, 10, 9, 14, 45), "vUWS Moodle", "VM", "Assignment Submission Confirmed - INFO3002 Ethical Hacking", "Your assignment for INFO3002 has been successfully submitted...", False, False),
    (datetime(2025, 10, 9, 11, 30), "Dr. Sarah Mitchell", "SM", "Feedback Available - COMP2027 Cyber Security", "I've reviewed your Security Architecture assignment...", True, False),
    (datetime(2025, 10, 8, 9, 0), "vUWS Moodle", "VM", "⚠️ REMINDER: INFO3014 Assignment Due Tomorrow", "Your Digital Forensics assignment is due tomorrow...", True, True),
    (datetime(2025, 10, 7, 10, 30), "vUWS Moodle", "VM", "🚨 URGENT: Missed Assignment - INFO2008", "You have missed the submission deadline...", True, True),
    (datetime(2025, 10, 6, 15, 20), "Prof. Michael Chen", "MC", "Excellent Work on BEHV3018 Research Paper", "Congratulations on your outstanding work...", False, False),
    (datetime(2025, 10, 5, 18, 30), "WSU Student Services", "WS", "📅 Mid-Semester Break: October 14-18, 2025", "Important information about the upcoming break...", False, False),
    (datetime(2025, 10, 4, 12, 0), "WSU Events", "WE", "🎊 O-Week 2026: Student Leader Applications Open!", "Be part of the O-Week team...", True, False),
    (datetime(2025, 10, 3, 16, 45), "WSU Library", "WL", "📚 New Cyber Security Resources Available", "Check out our new eBooks and databases...", False, False),
    (datetime(2025, 10, 2, 10, 15), "vUWS Moodle", "VM", "Assignment Confirmed - COMP2020 Web App Project", "Your Full Stack project has been submitted...", False, False),
    
    # Sept 2025
    (datetime(2025, 9, 30, 14, 20), "WSU Clubs & Societies", "WC", "🎮 Cyber Security Club: CTF Competition This Weekend!", "Join us for an exciting Capture The Flag...", True, False),
    (datetime(2025, 9, 28, 22, 45), "vUWS Moodle", "VM", "Submission Confirmed - MATH2006 Statistical Analysis", "Your assignment has been successfully submitted...", False, False),
    (datetime(2025, 9, 25, 11, 0), "Dr. James Wong", "JW", "Great Work on INFO2008 Incident Response Plan", "Feedback on your incident response assignment...", False, False),
    (datetime(2025, 9, 22, 9, 30), "vUWS Moodle", "VM", "⚠️ REMINDER: COMP1013 Project Due in 3 Days", "Your Analytics Programming project is due soon...", True, True),
    (datetime(2025, 9, 20, 16, 0), "WSU Sport & Recreation", "SR", "🏃 Campus Running Club: Join Us This Thursday!", "Get fit and meet new people...", False, False),
    (datetime(2025, 9, 18, 13, 30), "vUWS Moodle", "VM", "Assignment Submission - INFO2006 Usable Security", "Your Security Usability Assessment submitted...", False, False),
    (datetime(2025, 9, 15, 10, 45), "Dr. Emma Thompson", "ET", "Feedback Available - MATH2006 Experimental Design", "Your statistical analysis has been graded...", True, False),
    (datetime(2025, 9, 12, 14, 20), "WSU Career Services", "CS", "💼 Tech Industry Careers Fair - September 25", "Meet employers from leading tech companies...", False, False),
    (datetime(2025, 9, 10, 11, 15), "vUWS Moodle", "VM", "Reminder: BEHV1025 UX Design Assignment Due Next Week", "Your Usable Design assignment is due soon...", True, True),
    (datetime(2025, 9, 8, 19, 30), "WSU Events", "WE", "🎉 Spring Festival: Food, Music & Fun!", "Celebrate spring with the WSU community...", False, False),
    
    # August 2025
    (datetime(2025, 8, 30, 15, 45), "vUWS Moodle", "VM", "Assignment Confirmed - INFO3016 Community Placement Reflection", "Your weekly reflection has been submitted...", False, False),
    (datetime(2025, 8, 28, 10, 0), "Prof. David Kumar", "DK", "Outstanding Performance in COMP2004 Networking", "Congratulations on your excellent work...", False, False),
    (datetime(2025, 8, 25, 14, 30), "WSU IT Support", "IT", "🔧 System Maintenance: Sunday August 31", "vUWS will be unavailable for maintenance...", False, False),
    (datetime(2025, 8, 22, 16, 20), "vUWS Moodle", "VM", "🚨 Missed Assignment - HUMN1064 Digital Identities Essay", "You have not submitted your essay...", True, True),
    (datetime(2025, 8, 20, 11, 45), "WSU Library", "WL", "📖 Study Skills Workshop: Effective Note-Taking", "Improve your study techniques...", False, False),
    (datetime(2025, 8, 18, 9, 15), "vUWS Moodle", "VM", "Submission Confirmed - COMP2027 Cyber Security Audit", "Your security audit report submitted...", False, False),
    (datetime(2025, 8, 15, 13, 0), "Dr. Sarah Mitchell", "SM", "Impressive Work on COMP2027 Security Project", "Your security architecture exceeded expectations...", False, False),
    (datetime(2025, 8, 12, 17, 30), "WSU Student Services", "WS", "💰 Scholarships Available: Apply Before August 31", "Don't miss out on scholarship opportunities...", False, False),
    (datetime(2025, 8, 10, 10, 30), "vUWS Moodle", "VM", "Reminder: INFO3002 Penetration Test Due in 5 Days", "Your ethical hacking assignment is due soon...", True, True),
    (datetime(2025, 8, 8, 14, 45), "WSU Clubs & Societies", "WC", "🎲 Board Game Night: Friday August 15", "Join us for a fun evening of games...", False, False),
    
    # July 2025
    (datetime(2025, 7, 30, 16, 0), "vUWS Moodle", "VM", "Assignment Confirmed - BEHV3018 Psychology Research", "Your research paper has been submitted...", False, False),
    (datetime(2025, 7, 28, 11, 20), "Prof. Michael Chen", "MC", "Excellent Analysis in BEHV3018 Assignment", "Your understanding of cyberpsychology is impressive...", False, False),
    (datetime(2025, 7, 25, 9, 45), "WSU Student Services", "WS", "📅 Semester 2 Census Date: July 31, 2025", "Important enrollment deadline approaching...", False, True),
    (datetime(2025, 7, 22, 15, 30), "vUWS Moodle", "VM", "Submission Confirmed - INFO2004 Social Engineering Case Study", "Your assignment has been received...", False, False),
    (datetime(2025, 7, 20, 10, 15), "WSU Events", "WE", "☕ Coffee & Study Session: Parramatta Library", "Study with fellow students...", False, False),
    (datetime(2025, 7, 18, 13, 45), "Dr. Lisa Anderson", "LA", "Feedback on INFO2004 Cyber Crime Assignment", "Your case study analysis was well-structured...", False, False),
    (datetime(2025, 7, 15, 16, 20), "vUWS Moodle", "VM", "⚠️ Reminder: INFS1016 Digital Transformation Essay Due Soon", "Your essay is due in 3 days...", True, True),
    (datetime(2025, 7, 12, 11, 0), "WSU Library", "WL", "📚 Extended Hours During Exam Period", "Library will be open 24/7 starting July 20...", False, False),
    (datetime(2025, 7, 10, 14, 30), "vUWS Moodle", "VM", "Assignment Confirmed - COMP1005 Python Programming Project", "Your programming assignment submitted successfully...", False, False),
    (datetime(2025, 7, 8, 9, 20), "WSU Sport & Recreation", "SR", "🏀 Basketball Tournament: Register Your Team!", "Intramural basketball competition starting August...", False, False),
    
    # June 2025
    (datetime(2025, 6, 30, 17, 45), "vUWS Moodle", "VM", "Semester 1 Results Available", "Your grades for Semester 1 2025 are now available...", True, False),
    (datetime(2025, 6, 28, 12, 15), "WSU Student Services", "WS", "🎓 Congratulations on Completing Semester 1!", "Well done on completing another semester...", False, False),
    (datetime(2025, 6, 25, 10, 30), "Prof. Robert Taylor", "RT", "Exceptional Work This Semester - COMP2020", "Your web development skills have improved significantly...", False, False),
    (datetime(2025, 6, 22, 15, 0), "WSU Events", "WE", "🎊 End of Semester Celebration: June 27", "Join us for food, music, and fun...", False, False),
    (datetime(2025, 6, 20, 11, 45), "vUWS Moodle", "VM", "Final Exam Schedule Available", "Your examination timetable is ready...", True, True),
    (datetime(2025, 6, 18, 14, 20), "WSU Library", "WL", "📖 Study Space Bookings Now Open", "Reserve your study room for exam prep...", False, False),
    (datetime(2025, 6, 15, 9, 30), "Dr. James Wong", "JW", "Great Progress in INFO2008 This Semester", "Your incident response work has been excellent...", False, False),
    (datetime(2025, 6, 12, 16, 15), "vUWS Moodle", "VM", "Assignment Confirmed - Final Project COMP2020", "Your full stack web application submitted...", False, False),
    (datetime(2025, 6, 10, 13, 0), "WSU Career Services", "CS", "💼 Resume Workshop: Make Your CV Stand Out", "Professional development session this Thursday...", False, False),
    (datetime(2025, 6, 8, 10, 45), "WSU IT Support", "IT", "🔒 Security Alert: Phishing Emails Detected", "Be cautious of suspicious emails...", False, True),
    
    # May 2025
    (datetime(2025, 5, 30, 15, 30), "vUWS Moodle", "VM", "Submission Confirmed - BEHV1025 UX Design Portfolio", "Your design portfolio has been received...", False, False),
    (datetime(2025, 5, 28, 11, 15), "Dr. Emma Thompson", "ET", "Strong Statistical Work in MATH2006", "Your experimental design was well-executed...", False, False),
    (datetime(2025, 5, 25, 14, 45), "WSU Student Services", "WS", "📚 SWOT VAC: Study Week May 27 - June 2", "No classes - focus on exam preparation...", False, False),
    (datetime(2025, 5, 22, 10, 0), "vUWS Moodle", "VM", "⚠️ Reminder: Multiple Assignments Due This Week", "You have 3 assignments due before May 26...", True, True),
    (datetime(2025, 5, 20, 16, 30), "WSU Clubs & Societies", "WC", "🎮 Gaming Night: Multiplayer Madness!", "Bring your friends for an epic gaming session...", False, False),
    (datetime(2025, 5, 18, 12, 45), "vUWS Moodle", "VM", "Assignment Confirmed - INFO3014 Digital Forensics Report", "Your forensic analysis has been submitted...", False, False),
    (datetime(2025, 5, 15, 9, 20), "WSU Events", "WE", "🍕 Free Pizza Day: Celebrate Getting Through Semester!", "Free lunch at Parramatta Campus Plaza...", False, False),
    (datetime(2025, 5, 12, 14, 0), "Prof. David Kumar", "DK", "Excellent Network Design - COMP2004", "Your networking project demonstrated mastery...", False, False),
    (datetime(2025, 5, 10, 11, 30), "vUWS Moodle", "VM", "Submission Confirmed - HUMN1064 Digital Identity Essay", "Your essay on digital identities submitted...", False, False),
    (datetime(2025, 5, 8, 15, 15), "WSU Library", "WL", "📚 New Resources: Cyber Security Journal Access", "Access to top cybersecurity journals now available...", False, False),
    
    # April 2025
    (datetime(2025, 4, 30, 13, 45), "vUWS Moodle", "VM", "🚨 Missed Assignment - COMP1013 Analytics Project", "You have not submitted your data analytics assignment...", True, True),
    (datetime(2025, 4, 28, 10, 20), "WSU Student Services", "WS", "🎓 Mid-Semester Results Now Available", "Check vUWS for your progress reports...", True, False),
    (datetime(2025, 4, 25, 16, 0), "Dr. Sarah Mitchell", "SM", "Mid-Semester Feedback - COMP2027", "Your progress in Cyber Security has been strong...", False, False),
    (datetime(2025, 4, 22, 11, 45), "WSU Events", "WE", "🎉 Autumn Festival: April 28 at Parramatta Campus", "Food trucks, live music, and activities...", False, False),
    (datetime(2025, 4, 20, 14, 30), "vUWS Moodle", "VM", "Assignment Confirmed - BEHV1026 Cyber Behaviour Survey", "Your survey analysis has been submitted...", False, False),
    (datetime(2025, 4, 18, 9, 15), "WSU Career Services", "CS", "💼 Internship Opportunities in Cyber Security", "Major companies seeking WSU students...", False, False),
    (datetime(2025, 4, 15, 15, 45), "vUWS Moodle", "VM", "Reminder: INFO2006 Usable Security Assignment Due Friday", "Your assignment is due in 3 days...", True, True),
    (datetime(2025, 4, 12, 12, 0), "WSU Sport & Recreation", "SR", "🏊 Swimming Lessons: Register Now!", "Beginners welcome - classes start May 1...", False, False),
    (datetime(2025, 4, 10, 10, 30), "Dr. Lisa Anderson", "LA", "Good Progress on INFO2004 Case Studies", "Your cyber crime analysis is developing well...", False, False),
    (datetime(2025, 4, 8, 16, 20), "vUWS Moodle", "VM", "Assignment Confirmed - INFS1016 Digital Transformation Report", "Your transformation strategy submitted...", False, False),
    
    # March 2025
    (datetime(2025, 3, 30, 14, 15), "WSU Student Services", "WS", "📅 Semester 1 Census Date: March 31, 2025", "Last day to withdraw without financial penalty...", False, True),
    (datetime(2025, 3, 28, 11, 0), "vUWS Moodle", "VM", "Submission Confirmed - COMP1005 Programming Assignment 2", "Your Python project has been received...", False, False),
    (datetime(2025, 3, 25, 15, 30), "WSU Library", "WL", "📖 Referencing Workshop: APA Style Masterclass", "Learn proper citation techniques...", False, False),
    (datetime(2025, 3, 22, 10, 45), "WSU Clubs & Societies", "WC", "🎭 Drama Club Presents: Cyber Thriller Play", "Original production about cybercrime...", False, False),
    (datetime(2025, 3, 20, 13, 20), "vUWS Moodle", "VM", "⚠️ Reminder: INFO3016 Placement Reflection Due Monday", "Your community placement reflection is due...", True, True),
    (datetime(2025, 3, 18, 9, 0), "Prof. Michael Chen", "MC", "Interesting Perspectives in BEHV3018 Discussion", "Your contributions to online discussions are valuable...", False, False),
    (datetime(2025, 3, 15, 16, 45), "vUWS Moodle", "VM", "Assignment Confirmed - MATH2006 Statistical Report", "Your experimental design report submitted...", False, False),
    (datetime(2025, 3, 12, 12, 30), "WSU Events", "WE", "🎵 Live Music Lunchtime Concert", "Local bands performing at campus plaza...", False, False),
    (datetime(2025, 3, 10, 10, 15), "Dr. James Wong", "JW", "Strong Start in INFO2008", "Your early work shows good understanding...", False, False),
    (datetime(2025, 3, 8, 14, 45), "vUWS Moodle", "VM", "Submission Confirmed - COMP2020 Web Development Quiz", "Your online quiz has been completed...", False, False),
    
    # February 2025
    (datetime(2025, 2, 28, 16, 0), "WSU Student Services", "WS", "📚 Academic Support Services Available", "Free tutoring and study skills workshops...", False, False),
    (datetime(2025, 2, 25, 11, 30), "vUWS Moodle", "VM", "First Assignment Posted - COMP2027 Cyber Security", "Your first assessment is now available...", True, False),
    (datetime(2025, 2, 22, 13, 45), "WSU Events", "WE", "🎉 Welcome BBQ: Meet Your Classmates!", "Free food and fun activities this Friday...", False, False),
    (datetime(2025, 2, 20, 10, 0), "WSU IT Support", "IT", "💻 Wi-Fi Setup Guide for New Students", "Connect to WSU-Secure network easily...", False, False),
    (datetime(2025, 2, 18, 15, 15), "Dr. Sarah Mitchell", "SM", "Welcome to COMP2027 - Cyber Security", "Looking forward to working with you this semester...", False, False),
    (datetime(2025, 2, 15, 12, 0), "WSU Library", "WL", "📚 Library Orientation Tours This Week", "Learn how to use library resources effectively...", False, False),
    (datetime(2025, 2, 12, 9, 30), "vUWS Moodle", "VM", "Classes Start Monday: Are You Ready?", "First day of classes - February 17, 2025...", True, False),
    (datetime(2025, 2, 10, 14, 20), "WSU Student Services", "WS", "🎓 Orientation Week Schedule: Feb 10-14", "Welcome to Semester 1, 2025...", False, False),
]

# Continue with 2024 and 2023 data (shortened for brevity)
# ... add more dates here

for i, item in enumerate(data, 1):
    dt = item[0]
    email = {
        "id": i,
        "sender": item[1],
        "avatar": item[2],
        "subject": item[3],
        "preview": item[4],
        "time": ft(dt),
        "date": dt.strftime("%A, %d %B %Y, %I:%M %p"),
        "unread": item[5],
        "body": item[3] + "\n\n[Full email content would go here]",
        "category": gc(dt)
    }
    if item[6]:
        email["important"] = True
    emails.append(email)

with open('/Users/amandeepjandu/Desktop/outlook-clone/src/data/emails.json', 'w') as f:
    json.dump(emails, f, indent=2, ensure_ascii=False)

print(f"✅ Generated {len(emails)} emails successfully!")
