from enum import Enum

class TransactionTableRow_billableUnit(str, Enum):
    Lead_received = "lead_received",
    Phone_identity_lookup = "phone_identity_lookup",
    Sms_segment = "sms_segment",
    Mms_message = "mms_message",
    Email_message = "email_message",
    Voice_minute = "voice_minute",
    Call_attempt = "call_attempt",
    Phone_number_month = "phone_number_month",
    Warmup_sms_segment = "warmup_sms_segment",
    Warmup_voice_minute = "warmup_voice_minute",
    Website_setup = "website_setup",
    Openai_operation = "openai_operation",
    Domain_registration = "domain_registration",
    OneZerodlc_application = "10dlc_application",
    OneZerodlc_campaign_month = "10dlc_campaign_month",
    Payment_processing_fee = "payment_processing_fee",
    Connection_action = "connection_action",
    Automation_run = "automation_run",
    Market_lead = "market_lead",
    Ai_credit = "ai_credit",

