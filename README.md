Role-Based Lead Classification & Intelligent Chatbot Routing System

📌 Project Overview

This project implements a role-based lead automation and secure chatbot routing system designed for internship evaluation.

The system:

Automatically classifies leads into predefined system roles
Routes users to role-specific chatbots
Enforces strict knowledge isolation
Prevents cross-role data leakage
Demonstrates scalable system architecture thinking

This repository contains the complete working prototype, dataset, architecture diagrams, and final project report.

🎯 Core Objectives

✅ Automated role classification logic
✅ Role-based chatbot routing
✅ Knowledge isolation between roles
✅ Cross-role access prevention
✅ System architecture design
✅ Working executable prototype

📁 Repository Structure

Role-Based-Lead-Automation/
│
├── Task_Report.pdf                  # Final internship report (PDF)
├── chatbot_demo.py                  # Working Python prototype
├── leads_1000.csv                   # Dataset
├── Architecture_diagramss.md        # Architecture diagrams
├── Google_Sheet_Link.md             # Excel/Sheet automation reference
└── README.md                        # Project overview

🧠 Role Classification Logic

Lead roles are determined using rule-based mapping:

| Lead_Type       | System Role     |
| --------------- | --------------- |
| Buyer           | BUYER           |
| Channel Partner | CHANNEL_PARTNER |
| Site Visit      | SITE_VISIT      |
| Enquiry / Other | UNKNOWN         |


🔹 Python Classification (O(1) Lookup)

ROLE_MAPPING = {
    "Buyer": "BUYER",
    "Channel Partner": "CHANNEL_PARTNER",
    "Site Visit": "SITE_VISIT",
    "Enquiry": "UNKNOWN"
}

🔹 Google Sheets Formula

=IF(C2="Buyer","BUYER",
 IF(C2="Channel Partner","CHANNEL_PARTNER",
 IF(C2="Site Visit","SITE_VISIT","UNKNOWN")))


 🔁 Chatbot Routing Architecture

 User Input
    ↓
Role Classifier
    ↓
Chatbot Router
    ↓
Role-Specific Chatbot
    ↓
Knowledge Base (Isolated)
    ↓
Response Validator
    ↓
User Response


Each role has:

Separate chatbot logic
Restricted intent filtering
Controlled knowledge access
Response validation

🛡️ Knowledge Isolation Strategy

The system implements multi-layer protection:
Role-bound routing
Permission filtering
Prompt guards
Knowledge base segmentation
Response validation
Audit logging

This prevents:

Cross-role information access
Commission exposure to buyers
Financial details exposure to partners
Prompt injection attacks

💻 Running the Prototype

🔹 Requirements
Python 3.7+

🔹 Run Demo
python chatbot_demo.py

The demo will:

Load dataset
Classify leads
Display role distribution
Demonstrate chatbot routing
Show restricted intent blocking

📊 Dataset

File: leads_1000.csv

Columns:

Name
Phone Number
Buyer/Channel Partner/Enquiry/Site Visit

The prototype processes sample records to demonstrate scalability.

📄 Documentation

Full technical documentation is available in:

📘 Task_Report.pdf

The report includes:

Approach and design explanation
Formula logic and automation structure
Chatbot routing and isolation strategy
Architecture diagrams
Security controls
Monitoring and audit strategy
Working model explanation

📐 Architecture Diagrams

Available in:
Architecture_diagramss.md

Includes:

High-level system architecture
Data flow diagram
Role classification flow

6-layer security model

📦 Key Deliverables

✅ Final internship report (PDF)
✅ Working Python prototype
✅ Dataset (CSV)
✅ Architecture documentation
✅ Automation sheet reference

🎓 Internship Evaluation Focus

This project demonstrates:

System design thinking
Secure role-based architecture
Automation logic implementation
Scalable design approach
Enterprise-level isolation strategy

📌 Project Status

Status: ✅ Completed and Ready for Evaluation

Author: Shyam A
Project Type: Internship Evaluation Submission
Version: 2.0
