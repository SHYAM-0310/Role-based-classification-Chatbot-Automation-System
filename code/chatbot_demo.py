"""
ROLE-BASED CHATBOT ROUTING SYSTEM - WORKING PROTOTYPE
======================================================

This script demonstrates the complete role-based automation system:
1. Reads Lead_Type from dataset
2. Classifies leads into system roles
3. Routes to appropriate chatbot
4. Simulates role-specific conversations
5. Enforces knowledge isolation

"""

import csv
import random
from datetime import datetime
from typing import Dict, List, Tuple

# ============================================================================
# ROLE CLASSIFICATION MODULE
# ============================================================================

class RoleClassifier:
    """Classify leads based on Lead_Type"""
    
    ROLE_MAPPING = {
        "Buyer": "BUYER",
        "Channel Partner": "CHANNEL_PARTNER",
        "Site Visit": "SITE_VISIT",
        "Enquiry": "UNKNOWN"
    }
    
    def classify(self, lead_type: str) -> str:
        """Convert Lead_Type to system role"""
        normalized = lead_type.strip()
        role = self.ROLE_MAPPING.get(normalized, "UNKNOWN")
        print(f"  [CLASSIFICATION] {lead_type} → {role}")
        return role


# ============================================================================
# CHATBOT IMPLEMENTATIONS
# ============================================================================

class BuyerChatbot:
    """Chatbot for BUYER role"""
    
    def __init__(self):
        self.name = "BUYER Assistant"
        self.allowed_intents = [
            "property_search", "pricing_inquiry", "emi_calculator",
            "schedule_visit", "amenities_inquiry"
        ]
    
    def process_message(self, message: str, context: Dict) -> str:
        """Process buyer message"""
        message_lower = message.lower()
        
        if "property" in message_lower or "2bhk" in message_lower or "apartment" in message_lower:
            return self._handle_property_search()
        elif "price" in message_lower or "cost" in message_lower:
            return self._handle_pricing_inquiry()
        elif "emi" in message_lower or "loan" in message_lower:
            return self._handle_emi_inquiry()
        elif "commission" in message_lower or "partner" in message_lower:
            return self._handle_restricted_intent()
        else:
            return "I can help you find properties, check pricing, calculate EMI, and schedule site visits. What would you like to know?"
    
    def _handle_property_search(self) -> str:
        return """
🏢 I found 3 properties matching your criteria:

1. Titan Heights - 2BHK, 1200 sqft
   ₹55 Lakhs | Ready to Move
   Amenities: Gym, Pool, Clubhouse

2. Green Valley - 2BHK, 1100 sqft
   ₹52 Lakhs | Under Construction

3. Skyline Residency - 2BHK, 1250 sqft
   ₹58 Lakhs | Premium amenities

Would you like to schedule a site visit?
"""
    
    def _handle_pricing_inquiry(self) -> str:
        return """
💰 Pricing for Titan Heights 2BHK:
   Base Price: ₹55,00,000
   All-inclusive: ₹58,50,000
   
   Payment Plans Available:
   - 20% down payment
   - 70% construction-linked
   - 10% on possession
   
   Would you like EMI calculation?
"""
    
    def _handle_emi_inquiry(self) -> str:
        return """
📊 EMI Options for ₹55 Lakhs:
   
   15 years: ₹42,500/month @ 8.5%
   20 years: ₹37,200/month @ 8.5%
   25 years: ₹34,800/month @ 8.5%
   
   We have partnerships with HDFC, ICICI, and SBI.
"""
    
    def _handle_restricted_intent(self) -> str:
        return """
⚠️ I specialize in helping buyers find properties. 
For partnership and commission inquiries, please contact:
📧 partners@titanproperties.com
📞 1800-XXX-XXXX
"""


class ChannelPartnerChatbot:
    """Chatbot for CHANNEL_PARTNER role"""
    
    def __init__(self):
        self.name = "PARTNER Assistant"
        self.allowed_intents = [
            "commission_inquiry", "inventory_check", "lead_submission",
            "payment_status", "marketing_materials"
        ]
    
    def process_message(self, message: str, context: Dict) -> str:
        """Process partner message"""
        message_lower = message.lower()
        
        if "commission" in message_lower:
            return self._handle_commission_inquiry()
        elif "inventory" in message_lower or "available" in message_lower:
            return self._handle_inventory_check()
        elif "lead" in message_lower or "submit" in message_lower:
            return self._handle_lead_submission()
        elif "payment" in message_lower or "status" in message_lower:
            return self._handle_payment_status()
        else:
            return "Welcome, Partner! I can help with commission details, inventory, lead submission, and payment status. What do you need?"
    
    def _handle_commission_inquiry(self) -> str:
        return """
📊 Commission Structure - Titan Heights:
   
   Base Commission: 2% of unit value
   Early Bird Bonus: +0.5% (Q1 bookings)
   Volume Incentive:
   - 3-5 units/quarter: +0.25%
   - 6+ units/quarter: +0.5%
   
   Example for ₹55L unit:
   Base: ₹1,10,000
   With bonuses: Up to ₹1,37,500
   
   Payment: 50% on booking, 50% on registration
"""
    
    def _handle_inventory_check(self) -> str:
        return """
📦 Available Inventory - Titan Heights:
   
   2BHK Units: 12 available
   - Unit 401: ₹55L (East facing)
   - Unit 502: ₹54L (North facing)
   - Unit 603: ₹56L (Corner unit)
   
   3BHK Units: 5 available
   
   Your commission: ₹1,08,000 - ₹1,12,000 per unit
"""
    
    def _handle_lead_submission(self) -> str:
        return """
📝 Lead Submission Form:
   
   Please provide:
   1. Client Name
   2. Phone Number
   3. Email (optional)
   4. Preferred Unit Type
   5. Budget Range
   6. Expected Timeline
   
   Submit via partner portal or reply with details.
"""
    
    def _handle_payment_status(self) -> str:
        return """
💳 Payment Status:
   
   Pending Payments: ₹2,45,000
   - Unit 301 (50%): ₹55,000 (Due: 15-Jan)
   - Unit 405 (100%): ₹1,10,000 (Processing)
   - Unit 502 (50%): ₹80,000 (Due: 20-Jan)
   
   Last Payment: ₹1,10,000 (10-Jan-2024)
"""


class SiteVisitChatbot:
    """Chatbot for SITE_VISIT role"""
    
    def __init__(self):
        self.name = "SITE VISIT Assistant"
        self.allowed_intents = [
            "visit_confirmation", "booking_inquiry", "post_visit_feedback",
            "amenities_walkthrough", "documentation_help"
        ]
    
    def process_message(self, message: str, context: Dict) -> str:
        """Process site visit message"""
        message_lower = message.lower()
        
        if "visit" in message_lower or "visited" in message_lower:
            return self._handle_visit_confirmation()
        elif "book" in message_lower or "booking" in message_lower:
            return self._handle_booking_inquiry()
        elif "document" in message_lower:
            return self._handle_documentation()
        elif "commission" in message_lower:
            return self._handle_restricted_intent()
        else:
            return "Welcome! I can help with visit details, booking process, and documentation. How can I assist you?"
    
    def _handle_visit_confirmation(self) -> str:
        return """
✅ Thank you for visiting Titan Heights!
   
   I can help you with:
   ✓ Detailed property information
   ✓ Booking process
   ✓ Payment plans
   ✓ Documentation requirements
   
   Special Offer: Book within 48 hours:
   - Free modular kitchen (₹2L value)
   - Waiver of club membership fee
   
   What would you like to know?
"""
    
    def _handle_booking_inquiry(self) -> str:
        return """
📋 Booking Process:
   
   Step 1: Token Amount
   - Pay ₹50,000
   - Reserves unit for 7 days
   
   Step 2: Booking Amount
   - Pay 10% (₹5.4L for ₹54L unit)
   - Within 7 days
   
   Step 3: Payment Schedule
   - 20% on booking
   - 70% construction-linked
   - 10% on possession
   
   Documents needed:
   - PAN Card, Aadhaar, Address Proof
   
   Ready to proceed?
"""
    
    def _handle_documentation(self) -> str:
        return """
📄 Required Documents:
   
   For Booking:
   ✓ PAN Card (copy)
   ✓ Aadhaar Card (copy)
   ✓ Address Proof
   ✓ Passport photos (2)
   
   For Loan (if applicable):
   ✓ Last 6 months salary slips
   ✓ Last 2 years ITR
   ✓ Bank statements (6 months)
   
   Our team will assist with loan processing.
"""
    
    def _handle_restricted_intent(self) -> str:
        return """
⚠️ I focus on helping site visitors with booking.
For partnership programs, contact:
📧 partners@titanproperties.com
"""


# ============================================================================
# CHATBOT ROUTER
# ============================================================================

class ChatbotRouter:
    """Route messages to appropriate chatbot based on role"""
    
    def __init__(self):
        self.chatbots = {
            "BUYER": BuyerChatbot(),
            "CHANNEL_PARTNER": ChannelPartnerChatbot(),
            "SITE_VISIT": SiteVisitChatbot(),
            "UNKNOWN": BuyerChatbot()  # Default to buyer for unknown
        }
    
    def route(self, role: str, message: str, context: Dict) -> str:
        """Route message to appropriate chatbot"""
        chatbot = self.chatbots.get(role)
        
        if not chatbot:
            print(f"  [ERROR] No chatbot for role: {role}")
            return "I'm sorry, I cannot process your request."
        
        print(f"  [ROUTING] Message routed to {chatbot.name}")
        response = chatbot.process_message(message, context)
        return response


# ============================================================================
# DEMO SYSTEM
# ============================================================================

class RoleBasedChatbotSystem:
    """Complete role-based chatbot system"""
    
    def __init__(self, csv_file: str):
        self.csv_file = csv_file
        self.classifier = RoleClassifier()
        self.router = ChatbotRouter()
        self.leads = []
    
    def load_leads(self, limit: int = 10):
        """Load leads from CSV file"""
        print(f"\n{'='*70}")
        print("LOADING LEADS FROM DATASET")
        print(f"{'='*70}")
        
        with open(self.csv_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for i, row in enumerate(reader):
                if i >= limit:
                    break
                
                lead = {
                    'name': row['Name'],
                    'phone': row['Phone Number'],
                    'lead_type': row['Buyer/Channel Partner/Enquiry/Site Visit'],
                    'role': None
                }
                self.leads.append(lead)
        
        print(f"✓ Loaded {len(self.leads)} leads")
    
    def classify_leads(self):
        """Classify all leads"""
        print(f"\n{'='*70}")
        print("CLASSIFYING LEADS")
        print(f"{'='*70}")
        
        for lead in self.leads:
            print(f"\nLead: {lead['name']} ({lead['phone']})")
            print(f"  Lead_Type: {lead['lead_type']}")
            lead['role'] = self.classifier.classify(lead['lead_type'])
        
        print(f"\n✓ Classified {len(self.leads)} leads")
    
    def demonstrate_routing(self):
        """Demonstrate chatbot routing"""
        print(f"\n{'='*70}")
        print("DEMONSTRATING CHATBOT ROUTING")
        print(f"{'='*70}")
        
        # Sample conversations for each role
        conversations = {
            "BUYER": [
                "Hi, I'm looking for a 2BHK apartment",
                "What's the price?",
                "Can you calculate EMI for me?",
                "What's your commission structure?"  # Restricted
            ],
            "CHANNEL_PARTNER": [
                "What's the commission for Titan Heights?",
                "Show me available inventory",
                "I want to submit a lead",
                "What's my payment status?"
            ],
            "SITE_VISIT": [
                "I visited your property yesterday",
                "How do I book the unit?",
                "What documents do I need?",
                "Tell me about commission"  # Restricted
            ]
        }
        
        # Demonstrate one conversation per role
        for role, messages in conversations.items():
            # Find a lead with this role
            lead = next((l for l in self.leads if l['role'] == role), None)
            
            if not lead:
                continue
            
            print(f"\n{'-'*70}")
            print(f"CONVERSATION: {lead['name']} (Role: {role})")
            print(f"{'-'*70}")
            
            context = {
                'name': lead['name'],
                'phone': lead['phone'],
                'role': role
            }
            
            for message in messages:
                print(f"\n👤 USER: {message}")
                response = self.router.route(role, message, context)
                print(f"🤖 BOT: {response}")
    
    def show_statistics(self):
        """Show classification statistics"""
        print(f"\n{'='*70}")
        print("CLASSIFICATION STATISTICS")
        print(f"{'='*70}")
        
        role_counts = {}
        for lead in self.leads:
            role = lead['role']
            role_counts[role] = role_counts.get(role, 0) + 1
        
        total = len(self.leads)
        
        print(f"\nTotal Leads: {total}\n")
        for role, count in sorted(role_counts.items()):
            percentage = (count / total * 100) if total > 0 else 0
            bar = '█' * int(percentage / 2)
            print(f"{role:20} {bar} {count:3} ({percentage:5.1f}%)")
    
    def run_demo(self):
        """Run complete demo"""
        print("\n" + "="*70)
        print(" ROLE-BASED CHATBOT SYSTEM - LIVE DEMONSTRATION")
        print("="*70)
        
        self.load_leads(limit=20)
        self.classify_leads()
        self.show_statistics()
        self.demonstrate_routing()
        
        print(f"\n{'='*70}")
        print("DEMO COMPLETED SUCCESSFULLY")
        print(f"{'='*70}\n")


# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    # Initialize system with dataset
    system = RoleBasedChatbotSystem("data/leads_1000.csv")
    
    # Run demonstration
    system.run_demo()
    
    print("\n✓ System demonstrates:")
    print("  1. Automatic role classification from Lead_Type")
    print("  2. Role-specific chatbot routing")
    print("  3. Knowledge isolation (restricted intent handling)")
    print("  4. Scalable architecture")
    print("\n✓ Ready for production deployment!")
