from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .id_name_value import IdNameValue
    from .organization_calling_settings import OrganizationCallingSettings
    from .organization_response_activation import OrganizationResponse_activation
    from .organization_response_address import OrganizationResponse_address
    from .organization_response_billing_address import OrganizationResponse_billingAddress
    from .organization_response_billing_plan import OrganizationResponse_billingPlan
    from .organization_response_billing_state import OrganizationResponse_billingState
    from .organization_response_compliance_policy import OrganizationResponse_compliancePolicy
    from .organization_response_ein_document import OrganizationResponse_einDocument
    from .organization_response_setup_status import OrganizationResponse_setupStatus
    from .organization_response_setup_step import OrganizationResponse_setupStep
    from .organization_response_site import OrganizationResponse_site
    from .organization_response_status import OrganizationResponse_status
    from .organization_response_subscription_status import OrganizationResponse_subscriptionStatus
    from .organization_response_user import OrganizationResponse_user

@dataclass
class OrganizationResponse(AdditionalDataHolder, Parsable):
    """
    Describes organization profile data returned by Leadping.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Current wallet balance available to the organization.
    account_balance: Optional[float] = None
    # Describes organization activation state data used in Leadping API requests and responses.
    activation: Optional[OrganizationResponse_activation] = None
    # Describes a physical or mailing address using international locality, administrative-area, postal-code, and country fields.
    address: Optional[OrganizationResponse_address] = None
    # Wallet refill amount charged when automatic refill is triggered.
    auto_refill_amount: Optional[float] = None
    # Indicates whether automatic wallet refill is enabled for the organization.
    auto_refill_enabled: Optional[bool] = None
    # Wallet balance threshold that triggers automatic refill.
    auto_refill_trigger: Optional[float] = None
    # Restores the previous status after the last upcoming appointment completes or becomes overdue.
    automatically_clear_appointment_set: Optional[bool] = None
    # Sets the lead to Appointment set when an appointment is created.
    automatically_mark_appointment_set: Optional[bool] = None
    # Automatically advances new leads after a confirmed outbound call attempt. Enabled by default.
    automatically_mark_leads_called: Optional[bool] = None
    # Automatically advances new leads when an outbound message is delivered.
    automatically_mark_leads_messaged: Optional[bool] = None
    # Describes a physical or mailing address using international locality, administrative-area, postal-code, and country fields.
    billing_address: Optional[OrganizationResponse_billingAddress] = None
    # Stored billing contact email for the organization.
    billing_contact_email: Optional[str] = None
    # Name used for invoices, receipts, and payment processor billing records.
    billing_name: Optional[str] = None
    # Identifies the Leadping subscription plan that determines organization features, allowances, and billing behavior.
    billing_plan: Optional[OrganizationResponse_billingPlan] = None
    # Customer-safe billing state for a Leadping organization.
    billing_state: Optional[OrganizationResponse_billingState] = None
    # Tax identifier printed on billing documents. This may differ from the organization verification EIN.
    billing_tax_id: Optional[str] = None
    # Destination status for outbound call attempts. Null uses the built-in Called status.
    called_lead_status_id: Optional[str] = None
    # Organization preferences for call recording, transcription and AI summaries.
    calling_settings: Optional[OrganizationCallingSettings] = None
    # Describes organization compliance policy data used in Leadping API requests and responses.
    compliance_policy: Optional[OrganizationResponse_compliancePolicy] = None
    # UTC timestamp when the resource was created.
    created_at: Optional[datetime.datetime] = None
    # Human-readable description that explains this organization profile response to API users.
    description: Optional[str] = None
    # Domain name connected to the organization website or activation workflow.
    domain: Optional[str] = None
    # Days to look back when rejecting duplicate submissions across the organization. Zero allows duplicates.
    duplicate_lead_lookback_days: Optional[int] = None
    # Employer Identification Number used for organization and 10DLC verification.
    ein: Optional[str] = None
    # Extends an identifier-and-name resource reference with an optional string value used for display or selection metadata.
    ein_document: Optional[OrganizationResponse_einDocument] = None
    # Indicates whether this organization profile response is active and available in the Leadping API.
    enabled: Optional[bool] = None
    # Contact-address states excluded from new lead intake across this organization.
    excluded_states: Optional[list[str]] = None
    # Stable unique identifier of the resource.
    id: Optional[str] = None
    # Whether this record belongs to demo data.
    is_demo: Optional[bool] = None
    # Wallet balance in USD at or below which the organization receives a low-balance warning.
    low_balance_warning_threshold: Optional[float] = None
    # Destination status for delivered outbound messages.
    messaged_lead_status_id: Optional[str] = None
    # UTC timestamp when the resource was last modified, or null when it has not been updated.
    modified_at: Optional[datetime.datetime] = None
    # Human-readable display name of the resource.
    name: Optional[str] = None
    # Statuses excluded from Next call.
    next_call_excluded_status_ids: Optional[list[str]] = None
    # Tags that exclude a lead from Next call.
    next_call_excluded_tag_ids: Optional[list[str]] = None
    # Additional statuses eligible for Next call.
    next_call_included_status_ids: Optional[list[str]] = None
    # Phone details for the lead, user, or organization represented by this organization profile response.
    phone: Optional[str] = None
    # Phone numbers assigned to this organization.
    phones: Optional[list[IdNameValue]] = None
    # Alternate organization name or DBA shown in Leadping.
    secondary_name: Optional[str] = None
    # Describes a user's progress through required Leadping profile and account setup tasks.
    setup_status: Optional[OrganizationResponse_setupStatus] = None
    # Identifies a discrete billing, telephony, compliance, or configuration stage in organization provisioning.
    setup_step: Optional[OrganizationResponse_setupStep] = None
    # Provides a compact API reference to another resource using its stable identifier and human-readable display name.
    site: Optional[OrganizationResponse_site] = None
    # Describes an organization's account lifecycle and whether it can actively use Leadping services.
    status: Optional[OrganizationResponse_status] = None
    # Describes an organization's billing subscription lifecycle, including trial, active, delinquent, canceled, and expired states.
    subscription_status: Optional[OrganizationResponse_subscriptionStatus] = None
    # Default timezone for organization reporting and display when a user has no personal preference.
    time_zone_id: Optional[str] = None
    # Provides a compact API reference to another resource using its stable identifier and human-readable display name.
    user: Optional[OrganizationResponse_user] = None
    # Industry vertical used for lead routing, compliance review, and reporting.
    vertical: Optional[str] = None
    # Organization website URL used for compliance, brand review, and lead attribution.
    website: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> OrganizationResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: OrganizationResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return OrganizationResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .id_name_value import IdNameValue
        from .organization_calling_settings import OrganizationCallingSettings
        from .organization_response_activation import OrganizationResponse_activation
        from .organization_response_address import OrganizationResponse_address
        from .organization_response_billing_address import OrganizationResponse_billingAddress
        from .organization_response_billing_plan import OrganizationResponse_billingPlan
        from .organization_response_billing_state import OrganizationResponse_billingState
        from .organization_response_compliance_policy import OrganizationResponse_compliancePolicy
        from .organization_response_ein_document import OrganizationResponse_einDocument
        from .organization_response_setup_status import OrganizationResponse_setupStatus
        from .organization_response_setup_step import OrganizationResponse_setupStep
        from .organization_response_site import OrganizationResponse_site
        from .organization_response_status import OrganizationResponse_status
        from .organization_response_subscription_status import OrganizationResponse_subscriptionStatus
        from .organization_response_user import OrganizationResponse_user

        from .id_name_value import IdNameValue
        from .organization_calling_settings import OrganizationCallingSettings
        from .organization_response_activation import OrganizationResponse_activation
        from .organization_response_address import OrganizationResponse_address
        from .organization_response_billing_address import OrganizationResponse_billingAddress
        from .organization_response_billing_plan import OrganizationResponse_billingPlan
        from .organization_response_billing_state import OrganizationResponse_billingState
        from .organization_response_compliance_policy import OrganizationResponse_compliancePolicy
        from .organization_response_ein_document import OrganizationResponse_einDocument
        from .organization_response_setup_status import OrganizationResponse_setupStatus
        from .organization_response_setup_step import OrganizationResponse_setupStep
        from .organization_response_site import OrganizationResponse_site
        from .organization_response_status import OrganizationResponse_status
        from .organization_response_subscription_status import OrganizationResponse_subscriptionStatus
        from .organization_response_user import OrganizationResponse_user

        fields: dict[str, Callable[[Any], None]] = {
            "accountBalance": lambda n : setattr(self, 'account_balance', n.get_float_value()),
            "activation": lambda n : setattr(self, 'activation', n.get_object_value(OrganizationResponse_activation)),
            "address": lambda n : setattr(self, 'address', n.get_object_value(OrganizationResponse_address)),
            "autoRefillAmount": lambda n : setattr(self, 'auto_refill_amount', n.get_float_value()),
            "autoRefillEnabled": lambda n : setattr(self, 'auto_refill_enabled', n.get_bool_value()),
            "autoRefillTrigger": lambda n : setattr(self, 'auto_refill_trigger', n.get_float_value()),
            "automaticallyClearAppointmentSet": lambda n : setattr(self, 'automatically_clear_appointment_set', n.get_bool_value()),
            "automaticallyMarkAppointmentSet": lambda n : setattr(self, 'automatically_mark_appointment_set', n.get_bool_value()),
            "automaticallyMarkLeadsCalled": lambda n : setattr(self, 'automatically_mark_leads_called', n.get_bool_value()),
            "automaticallyMarkLeadsMessaged": lambda n : setattr(self, 'automatically_mark_leads_messaged', n.get_bool_value()),
            "billingAddress": lambda n : setattr(self, 'billing_address', n.get_object_value(OrganizationResponse_billingAddress)),
            "billingContactEmail": lambda n : setattr(self, 'billing_contact_email', n.get_str_value()),
            "billingName": lambda n : setattr(self, 'billing_name', n.get_str_value()),
            "billingPlan": lambda n : setattr(self, 'billing_plan', n.get_enum_value(OrganizationResponse_billingPlan)),
            "billingState": lambda n : setattr(self, 'billing_state', n.get_object_value(OrganizationResponse_billingState)),
            "billingTaxId": lambda n : setattr(self, 'billing_tax_id', n.get_str_value()),
            "calledLeadStatusId": lambda n : setattr(self, 'called_lead_status_id', n.get_str_value()),
            "callingSettings": lambda n : setattr(self, 'calling_settings', n.get_object_value(OrganizationCallingSettings)),
            "compliancePolicy": lambda n : setattr(self, 'compliance_policy', n.get_object_value(OrganizationResponse_compliancePolicy)),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "domain": lambda n : setattr(self, 'domain', n.get_str_value()),
            "duplicateLeadLookbackDays": lambda n : setattr(self, 'duplicate_lead_lookback_days', n.get_int_value()),
            "ein": lambda n : setattr(self, 'ein', n.get_str_value()),
            "einDocument": lambda n : setattr(self, 'ein_document', n.get_object_value(OrganizationResponse_einDocument)),
            "enabled": lambda n : setattr(self, 'enabled', n.get_bool_value()),
            "excludedStates": lambda n : setattr(self, 'excluded_states', n.get_collection_of_primitive_values(str)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "isDemo": lambda n : setattr(self, 'is_demo', n.get_bool_value()),
            "lowBalanceWarningThreshold": lambda n : setattr(self, 'low_balance_warning_threshold', n.get_float_value()),
            "messagedLeadStatusId": lambda n : setattr(self, 'messaged_lead_status_id', n.get_str_value()),
            "modifiedAt": lambda n : setattr(self, 'modified_at', n.get_datetime_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "nextCallExcludedStatusIds": lambda n : setattr(self, 'next_call_excluded_status_ids', n.get_collection_of_primitive_values(str)),
            "nextCallExcludedTagIds": lambda n : setattr(self, 'next_call_excluded_tag_ids', n.get_collection_of_primitive_values(str)),
            "nextCallIncludedStatusIds": lambda n : setattr(self, 'next_call_included_status_ids', n.get_collection_of_primitive_values(str)),
            "phone": lambda n : setattr(self, 'phone', n.get_str_value()),
            "phones": lambda n : setattr(self, 'phones', n.get_collection_of_object_values(IdNameValue)),
            "secondaryName": lambda n : setattr(self, 'secondary_name', n.get_str_value()),
            "setupStatus": lambda n : setattr(self, 'setup_status', n.get_enum_value(OrganizationResponse_setupStatus)),
            "setupStep": lambda n : setattr(self, 'setup_step', n.get_enum_value(OrganizationResponse_setupStep)),
            "site": lambda n : setattr(self, 'site', n.get_object_value(OrganizationResponse_site)),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(OrganizationResponse_status)),
            "subscriptionStatus": lambda n : setattr(self, 'subscription_status', n.get_enum_value(OrganizationResponse_subscriptionStatus)),
            "timeZoneId": lambda n : setattr(self, 'time_zone_id', n.get_str_value()),
            "user": lambda n : setattr(self, 'user', n.get_object_value(OrganizationResponse_user)),
            "vertical": lambda n : setattr(self, 'vertical', n.get_str_value()),
            "website": lambda n : setattr(self, 'website', n.get_str_value()),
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
        writer.write_float_value("accountBalance", self.account_balance)
        writer.write_object_value("activation", self.activation)
        writer.write_object_value("address", self.address)
        writer.write_float_value("autoRefillAmount", self.auto_refill_amount)
        writer.write_bool_value("autoRefillEnabled", self.auto_refill_enabled)
        writer.write_float_value("autoRefillTrigger", self.auto_refill_trigger)
        writer.write_bool_value("automaticallyClearAppointmentSet", self.automatically_clear_appointment_set)
        writer.write_bool_value("automaticallyMarkAppointmentSet", self.automatically_mark_appointment_set)
        writer.write_bool_value("automaticallyMarkLeadsCalled", self.automatically_mark_leads_called)
        writer.write_bool_value("automaticallyMarkLeadsMessaged", self.automatically_mark_leads_messaged)
        writer.write_object_value("billingAddress", self.billing_address)
        writer.write_str_value("billingContactEmail", self.billing_contact_email)
        writer.write_str_value("billingName", self.billing_name)
        writer.write_enum_value("billingPlan", self.billing_plan)
        writer.write_object_value("billingState", self.billing_state)
        writer.write_str_value("billingTaxId", self.billing_tax_id)
        writer.write_str_value("calledLeadStatusId", self.called_lead_status_id)
        writer.write_object_value("callingSettings", self.calling_settings)
        writer.write_object_value("compliancePolicy", self.compliance_policy)
        writer.write_datetime_value("createdAt", self.created_at)
        writer.write_str_value("description", self.description)
        writer.write_str_value("domain", self.domain)
        writer.write_int_value("duplicateLeadLookbackDays", self.duplicate_lead_lookback_days)
        writer.write_str_value("ein", self.ein)
        writer.write_object_value("einDocument", self.ein_document)
        writer.write_bool_value("enabled", self.enabled)
        writer.write_collection_of_primitive_values("excludedStates", self.excluded_states)
        writer.write_str_value("id", self.id)
        writer.write_bool_value("isDemo", self.is_demo)
        writer.write_float_value("lowBalanceWarningThreshold", self.low_balance_warning_threshold)
        writer.write_str_value("messagedLeadStatusId", self.messaged_lead_status_id)
        writer.write_datetime_value("modifiedAt", self.modified_at)
        writer.write_str_value("name", self.name)
        writer.write_collection_of_primitive_values("nextCallExcludedStatusIds", self.next_call_excluded_status_ids)
        writer.write_collection_of_primitive_values("nextCallExcludedTagIds", self.next_call_excluded_tag_ids)
        writer.write_collection_of_primitive_values("nextCallIncludedStatusIds", self.next_call_included_status_ids)
        writer.write_str_value("phone", self.phone)
        writer.write_collection_of_object_values("phones", self.phones)
        writer.write_str_value("secondaryName", self.secondary_name)
        writer.write_enum_value("setupStatus", self.setup_status)
        writer.write_enum_value("setupStep", self.setup_step)
        writer.write_object_value("site", self.site)
        writer.write_enum_value("status", self.status)
        writer.write_enum_value("subscriptionStatus", self.subscription_status)
        writer.write_str_value("timeZoneId", self.time_zone_id)
        writer.write_object_value("user", self.user)
        writer.write_str_value("vertical", self.vertical)
        writer.write_str_value("website", self.website)
        writer.write_additional_data_value(self.additional_data)
    

