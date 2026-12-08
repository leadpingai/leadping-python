from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .consent_verification_status import ConsentVerificationStatus
    from .lead_metadata_consent_certificate_type import LeadMetadata_consentCertificateType
    from .lead_metadata_sentiment import LeadMetadata_sentiment
    from .lead_metadata_source_metadata import LeadMetadata_sourceMetadata

@dataclass
class LeadMetadata(AdditionalDataHolder, Parsable):
    """
    Public Leadping API schema for lead attribution metadata data.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Phone number ID assigned to the lead, organization, or source.
    assigned_phone_number_id: Optional[str] = None
    # Source-reported IP address of the original visitor.
    capture_ip_address: Optional[str] = None
    # Source-reported user agent of the original visitor.
    capture_user_agent: Optional[str] = None
    # Timestamp when the source originally captured the inquiry.
    captured_at: Optional[datetime.datetime] = None
    # Reason Leadping blocked this operation for compliance.
    compliance_blocked_reason: Optional[str] = None
    # Compliance status used to decide whether Leadping can send messages.
    compliance_status: Optional[str] = None
    # User attestation of SMS consent from another source; does not establish independent verification.
    consent_attested: Optional[bool] = None
    # The provider responsible for a lead's consent certificate.
    consent_certificate_type: Optional[LeadMetadata_consentCertificateType] = None
    # Certificate URL used as proof of consumer consent.
    consent_certificate_url: Optional[str] = None
    # Server-issued time at which the source policy skipped certificate validation for this consent snapshot.
    consent_validation_skipped_at: Optional[datetime.datetime] = None
    # Leadping's assessment of the supporting consent evidence.
    consent_verification_status: Optional[ConsentVerificationStatus] = None
    # UTC timestamp when this lead attribution metadata was created.
    created_at: Optional[datetime.datetime] = None
    # ISO 4217 currency code for the lead acquisition price.
    currency: Optional[str] = None
    # Alias for price. When both are supplied, their amounts must agree.
    direct_post_price: Optional[float] = None
    # External system identifier used to reconcile this lead attribution metadata across integrations.
    external_id: Optional[str] = None
    # Bulk import batch ID that created or updated this lead.
    import_batch_id: Optional[str] = None
    # Stable source operation key. Reuse for retries, and change for a new submission.
    intake_idempotency_key: Optional[str] = None
    # IP address captured with the request for audit and compliance review.
    ip_address: Optional[str] = None
    # Indicates whether this lead was imported rather than captured through a live source.
    is_imported: Optional[bool] = None
    # Landing page URL where the lead submitted their information.
    landing_page: Optional[str] = None
    # Server-issued timestamp for successful Leadping Consent evidence and recipient validation.
    leadping_consent_checked_at: Optional[datetime.datetime] = None
    # The marketId property
    market_id: Optional[str] = None
    # The marketIntakeId property
    market_intake_id: Optional[str] = None
    # The marketName property
    market_name: Optional[str] = None
    # The marketPoolId property
    market_pool_id: Optional[str] = None
    # The marketPoolName property
    market_pool_name: Optional[str] = None
    # Organization ID that owns this lead's attribution metadata.
    organization_id: Optional[str] = None
    # Organization name captured at intake for searching lead attribution.
    organization_name: Optional[str] = None
    # System or workflow that created this event.
    origin: Optional[str] = None
    # Lead price or transaction price supplied to the Leadping API.
    price: Optional[float] = None
    # Product or offer associated with the lead or source.
    product: Optional[str] = None
    # Publisher ID supplied by the lead source for attribution.
    pub_id: Optional[str] = None
    # Referring page or traffic source that sent the lead into Leadping.
    referrer: Optional[str] = None
    # Seller-provided lead identifier used to deduplicate and reconcile lead delivery.
    seller_lead_id: Optional[str] = None
    # Interest expressed in the lead's first inbound text reply, independent of contact consent.
    sentiment: Optional[LeadMetadata_sentiment] = None
    # Completion time, including a first reply that has no positive or negative sentiment.
    sentiment_analyzed_at: Optional[datetime.datetime] = None
    # First inbound SMS selected for sentiment analysis. Later replies cannot replace it.
    sentiment_message_id: Optional[str] = None
    # Phone number where SMS consent was captured or evaluated.
    sms_consent_phone_number: Optional[str] = None
    # Current SMS consent status recorded for this lead.
    sms_consent_status: Optional[str] = None
    # UTC timestamp when the lead requested SMS help instructions.
    sms_help_requested_at: Optional[datetime.datetime] = None
    # UTC timestamp when the lead opted in to SMS communication.
    sms_opt_in_at: Optional[datetime.datetime] = None
    # UTC timestamp when the lead opted out of SMS communication.
    sms_opt_out_at: Optional[datetime.datetime] = None
    # Indicates whether the lead has opted out of SMS communication.
    sms_opted_out: Optional[bool] = None
    # Source-provided key-value metadata retained for lead attribution and integration troubleshooting.
    source_metadata: Optional[LeadMetadata_sourceMetadata] = None
    # Source name captured at intake for searching lead attribution.
    source_name: Optional[str] = None
    # Affiliate or publisher sub ID captured for lead attribution.
    sub_id: Optional[str] = None
    # UTC timestamp when Leadping last successfully checked the TrustedForm certificate URL availability.
    trusted_form_checked_at: Optional[datetime.datetime] = None
    # Server-issued timestamp when TrustedForm returned HTTP 400 or the certificate was already used by the organization; the evidence remains unverified.
    trusted_form_rejected_at: Optional[datetime.datetime] = None
    # Browser or client user agent captured when this lead attribution metadata was submitted.
    user_agent: Optional[str] = None
    # UTM campaign parameter captured for lead attribution reporting.
    utm_campaign: Optional[str] = None
    # UTM content parameter captured for lead attribution reporting.
    utm_content: Optional[str] = None
    # UTM medium parameter captured for lead attribution reporting.
    utm_medium: Optional[str] = None
    # UTM source parameter captured for lead attribution reporting.
    utm_source: Optional[str] = None
    # UTM term parameter captured for lead attribution reporting.
    utm_term: Optional[str] = None
    # Industry vertical used for lead routing, compliance review, and reporting.
    vertical: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> LeadMetadata:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: LeadMetadata
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return LeadMetadata()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .consent_verification_status import ConsentVerificationStatus
        from .lead_metadata_consent_certificate_type import LeadMetadata_consentCertificateType
        from .lead_metadata_sentiment import LeadMetadata_sentiment
        from .lead_metadata_source_metadata import LeadMetadata_sourceMetadata

        from .consent_verification_status import ConsentVerificationStatus
        from .lead_metadata_consent_certificate_type import LeadMetadata_consentCertificateType
        from .lead_metadata_sentiment import LeadMetadata_sentiment
        from .lead_metadata_source_metadata import LeadMetadata_sourceMetadata

        fields: dict[str, Callable[[Any], None]] = {
            "assignedPhoneNumberId": lambda n : setattr(self, 'assigned_phone_number_id', n.get_str_value()),
            "captureIpAddress": lambda n : setattr(self, 'capture_ip_address', n.get_str_value()),
            "captureUserAgent": lambda n : setattr(self, 'capture_user_agent', n.get_str_value()),
            "capturedAt": lambda n : setattr(self, 'captured_at', n.get_datetime_value()),
            "complianceBlockedReason": lambda n : setattr(self, 'compliance_blocked_reason', n.get_str_value()),
            "complianceStatus": lambda n : setattr(self, 'compliance_status', n.get_str_value()),
            "consentAttested": lambda n : setattr(self, 'consent_attested', n.get_bool_value()),
            "consentCertificateType": lambda n : setattr(self, 'consent_certificate_type', n.get_enum_value(LeadMetadata_consentCertificateType)),
            "consentCertificateUrl": lambda n : setattr(self, 'consent_certificate_url', n.get_str_value()),
            "consentValidationSkippedAt": lambda n : setattr(self, 'consent_validation_skipped_at', n.get_datetime_value()),
            "consentVerificationStatus": lambda n : setattr(self, 'consent_verification_status', n.get_enum_value(ConsentVerificationStatus)),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "currency": lambda n : setattr(self, 'currency', n.get_str_value()),
            "directPostPrice": lambda n : setattr(self, 'direct_post_price', n.get_float_value()),
            "externalId": lambda n : setattr(self, 'external_id', n.get_str_value()),
            "importBatchId": lambda n : setattr(self, 'import_batch_id', n.get_str_value()),
            "intakeIdempotencyKey": lambda n : setattr(self, 'intake_idempotency_key', n.get_str_value()),
            "ipAddress": lambda n : setattr(self, 'ip_address', n.get_str_value()),
            "isImported": lambda n : setattr(self, 'is_imported', n.get_bool_value()),
            "landingPage": lambda n : setattr(self, 'landing_page', n.get_str_value()),
            "leadpingConsentCheckedAt": lambda n : setattr(self, 'leadping_consent_checked_at', n.get_datetime_value()),
            "marketId": lambda n : setattr(self, 'market_id', n.get_str_value()),
            "marketIntakeId": lambda n : setattr(self, 'market_intake_id', n.get_str_value()),
            "marketName": lambda n : setattr(self, 'market_name', n.get_str_value()),
            "marketPoolId": lambda n : setattr(self, 'market_pool_id', n.get_str_value()),
            "marketPoolName": lambda n : setattr(self, 'market_pool_name', n.get_str_value()),
            "organizationId": lambda n : setattr(self, 'organization_id', n.get_str_value()),
            "organizationName": lambda n : setattr(self, 'organization_name', n.get_str_value()),
            "origin": lambda n : setattr(self, 'origin', n.get_str_value()),
            "price": lambda n : setattr(self, 'price', n.get_float_value()),
            "product": lambda n : setattr(self, 'product', n.get_str_value()),
            "pubId": lambda n : setattr(self, 'pub_id', n.get_str_value()),
            "referrer": lambda n : setattr(self, 'referrer', n.get_str_value()),
            "sellerLeadId": lambda n : setattr(self, 'seller_lead_id', n.get_str_value()),
            "sentiment": lambda n : setattr(self, 'sentiment', n.get_enum_value(LeadMetadata_sentiment)),
            "sentimentAnalyzedAt": lambda n : setattr(self, 'sentiment_analyzed_at', n.get_datetime_value()),
            "sentimentMessageId": lambda n : setattr(self, 'sentiment_message_id', n.get_str_value()),
            "smsConsentPhoneNumber": lambda n : setattr(self, 'sms_consent_phone_number', n.get_str_value()),
            "smsConsentStatus": lambda n : setattr(self, 'sms_consent_status', n.get_str_value()),
            "smsHelpRequestedAt": lambda n : setattr(self, 'sms_help_requested_at', n.get_datetime_value()),
            "smsOptInAt": lambda n : setattr(self, 'sms_opt_in_at', n.get_datetime_value()),
            "smsOptOutAt": lambda n : setattr(self, 'sms_opt_out_at', n.get_datetime_value()),
            "smsOptedOut": lambda n : setattr(self, 'sms_opted_out', n.get_bool_value()),
            "sourceMetadata": lambda n : setattr(self, 'source_metadata', n.get_object_value(LeadMetadata_sourceMetadata)),
            "sourceName": lambda n : setattr(self, 'source_name', n.get_str_value()),
            "subId": lambda n : setattr(self, 'sub_id', n.get_str_value()),
            "trustedFormCheckedAt": lambda n : setattr(self, 'trusted_form_checked_at', n.get_datetime_value()),
            "trustedFormRejectedAt": lambda n : setattr(self, 'trusted_form_rejected_at', n.get_datetime_value()),
            "userAgent": lambda n : setattr(self, 'user_agent', n.get_str_value()),
            "utmCampaign": lambda n : setattr(self, 'utm_campaign', n.get_str_value()),
            "utmContent": lambda n : setattr(self, 'utm_content', n.get_str_value()),
            "utmMedium": lambda n : setattr(self, 'utm_medium', n.get_str_value()),
            "utmSource": lambda n : setattr(self, 'utm_source', n.get_str_value()),
            "utmTerm": lambda n : setattr(self, 'utm_term', n.get_str_value()),
            "vertical": lambda n : setattr(self, 'vertical', n.get_str_value()),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_str_value("assignedPhoneNumberId", self.assigned_phone_number_id)
        writer.write_str_value("captureIpAddress", self.capture_ip_address)
        writer.write_str_value("captureUserAgent", self.capture_user_agent)
        writer.write_datetime_value("capturedAt", self.captured_at)
        writer.write_str_value("complianceBlockedReason", self.compliance_blocked_reason)
        writer.write_str_value("complianceStatus", self.compliance_status)
        writer.write_bool_value("consentAttested", self.consent_attested)
        writer.write_enum_value("consentCertificateType", self.consent_certificate_type)
        writer.write_str_value("consentCertificateUrl", self.consent_certificate_url)
        writer.write_datetime_value("consentValidationSkippedAt", self.consent_validation_skipped_at)
        writer.write_enum_value("consentVerificationStatus", self.consent_verification_status)
        writer.write_datetime_value("createdAt", self.created_at)
        writer.write_str_value("currency", self.currency)
        writer.write_float_value("directPostPrice", self.direct_post_price)
        writer.write_str_value("externalId", self.external_id)
        writer.write_str_value("importBatchId", self.import_batch_id)
        writer.write_str_value("intakeIdempotencyKey", self.intake_idempotency_key)
        writer.write_str_value("ipAddress", self.ip_address)
        writer.write_bool_value("isImported", self.is_imported)
        writer.write_str_value("landingPage", self.landing_page)
        writer.write_datetime_value("leadpingConsentCheckedAt", self.leadping_consent_checked_at)
        writer.write_str_value("marketId", self.market_id)
        writer.write_str_value("marketIntakeId", self.market_intake_id)
        writer.write_str_value("marketName", self.market_name)
        writer.write_str_value("marketPoolId", self.market_pool_id)
        writer.write_str_value("marketPoolName", self.market_pool_name)
        writer.write_str_value("organizationId", self.organization_id)
        writer.write_str_value("organizationName", self.organization_name)
        writer.write_str_value("origin", self.origin)
        writer.write_float_value("price", self.price)
        writer.write_str_value("product", self.product)
        writer.write_str_value("pubId", self.pub_id)
        writer.write_str_value("referrer", self.referrer)
        writer.write_str_value("sellerLeadId", self.seller_lead_id)
        writer.write_enum_value("sentiment", self.sentiment)
        writer.write_datetime_value("sentimentAnalyzedAt", self.sentiment_analyzed_at)
        writer.write_str_value("sentimentMessageId", self.sentiment_message_id)
        writer.write_str_value("smsConsentPhoneNumber", self.sms_consent_phone_number)
        writer.write_str_value("smsConsentStatus", self.sms_consent_status)
        writer.write_datetime_value("smsHelpRequestedAt", self.sms_help_requested_at)
        writer.write_datetime_value("smsOptInAt", self.sms_opt_in_at)
        writer.write_datetime_value("smsOptOutAt", self.sms_opt_out_at)
        writer.write_bool_value("smsOptedOut", self.sms_opted_out)
        writer.write_object_value("sourceMetadata", self.source_metadata)
        writer.write_str_value("sourceName", self.source_name)
        writer.write_str_value("subId", self.sub_id)
        writer.write_datetime_value("trustedFormCheckedAt", self.trusted_form_checked_at)
        writer.write_datetime_value("trustedFormRejectedAt", self.trusted_form_rejected_at)
        writer.write_str_value("userAgent", self.user_agent)
        writer.write_str_value("utmCampaign", self.utm_campaign)
        writer.write_str_value("utmContent", self.utm_content)
        writer.write_str_value("utmMedium", self.utm_medium)
        writer.write_str_value("utmSource", self.utm_source)
        writer.write_str_value("utmTerm", self.utm_term)
        writer.write_str_value("vertical", self.vertical)
        writer.write_additional_data_value(self.additional_data)
    

