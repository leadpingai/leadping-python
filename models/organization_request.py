from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .organization_request_address import OrganizationRequest_address

@dataclass
class OrganizationRequest(AdditionalDataHolder, Parsable):
    """
    Defines the fields clients can send when working with organization profile.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Describes a physical or mailing address using international locality, administrative-area, postal-code, and country fields.
    address: Optional[OrganizationRequest_address] = None
    # Restores the previous status after the last upcoming appointment completes or becomes overdue.
    automatically_clear_appointment_set: Optional[bool] = None
    # Sets the lead to Appointment set when an appointment is created.
    automatically_mark_appointment_set: Optional[bool] = None
    # Automatically advances new leads after a confirmed outbound call attempt. Enabled by default.
    automatically_mark_leads_called: Optional[bool] = None
    # Automatically advances new leads when an outbound message is delivered.
    automatically_mark_leads_messaged: Optional[bool] = None
    # Destination status for outbound call attempts. Null uses the built-in Called status.
    called_lead_status_id: Optional[str] = None
    # Human-readable description that explains this organization profile request to API users.
    description: Optional[str] = None
    # Days to look back when rejecting duplicate submissions across the organization. Zero allows duplicates.
    duplicate_lead_lookback_days: Optional[int] = None
    # Employer Identification Number used for organization and 10DLC verification.
    ein: Optional[str] = None
    # Contact-address states excluded from new lead intake across this organization.
    excluded_states: Optional[list[str]] = None
    # Whether the organization was formed less than 90 days ago.
    is_younger_than90: Optional[bool] = None
    # Wallet balance in USD at or below which the organization receives a low-balance warning.
    low_balance_warning_threshold: Optional[float] = None
    # Destination status for delivered outbound messages.
    messaged_lead_status_id: Optional[str] = None
    # Primary organization name.
    name: Optional[str] = None
    # Statuses excluded from Next call.
    next_call_excluded_status_ids: Optional[list[str]] = None
    # Tags that exclude a lead from Next call.
    next_call_excluded_tag_ids: Optional[list[str]] = None
    # Additional statuses eligible for Next call.
    next_call_included_status_ids: Optional[list[str]] = None
    # Main service or offer described during organization setup.
    offer: Optional[str] = None
    # Phone details for the lead, user, or organization represented by this organization profile request.
    phone: Optional[str] = None
    # Alternate organization name or DBA shown in Leadping.
    secondary_name: Optional[str] = None
    # Intended audience described during organization setup.
    target_audience: Optional[str] = None
    # Default timezone for organization reporting and display when a user has no personal preference.
    time_zone_id: Optional[str] = None
    # Industry vertical used for lead routing, compliance review, and reporting.
    vertical: Optional[str] = None
    # Organization website URL used for compliance, brand review, and lead attribution.
    website: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> OrganizationRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: OrganizationRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return OrganizationRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .organization_request_address import OrganizationRequest_address

        from .organization_request_address import OrganizationRequest_address

        fields: dict[str, Callable[[Any], None]] = {
            "address": lambda n : setattr(self, 'address', n.get_object_value(OrganizationRequest_address)),
            "automaticallyClearAppointmentSet": lambda n : setattr(self, 'automatically_clear_appointment_set', n.get_bool_value()),
            "automaticallyMarkAppointmentSet": lambda n : setattr(self, 'automatically_mark_appointment_set', n.get_bool_value()),
            "automaticallyMarkLeadsCalled": lambda n : setattr(self, 'automatically_mark_leads_called', n.get_bool_value()),
            "automaticallyMarkLeadsMessaged": lambda n : setattr(self, 'automatically_mark_leads_messaged', n.get_bool_value()),
            "calledLeadStatusId": lambda n : setattr(self, 'called_lead_status_id', n.get_str_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "duplicateLeadLookbackDays": lambda n : setattr(self, 'duplicate_lead_lookback_days', n.get_int_value()),
            "ein": lambda n : setattr(self, 'ein', n.get_str_value()),
            "excludedStates": lambda n : setattr(self, 'excluded_states', n.get_collection_of_primitive_values(str)),
            "isYoungerThan90": lambda n : setattr(self, 'is_younger_than90', n.get_bool_value()),
            "lowBalanceWarningThreshold": lambda n : setattr(self, 'low_balance_warning_threshold', n.get_float_value()),
            "messagedLeadStatusId": lambda n : setattr(self, 'messaged_lead_status_id', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "nextCallExcludedStatusIds": lambda n : setattr(self, 'next_call_excluded_status_ids', n.get_collection_of_primitive_values(str)),
            "nextCallExcludedTagIds": lambda n : setattr(self, 'next_call_excluded_tag_ids', n.get_collection_of_primitive_values(str)),
            "nextCallIncludedStatusIds": lambda n : setattr(self, 'next_call_included_status_ids', n.get_collection_of_primitive_values(str)),
            "offer": lambda n : setattr(self, 'offer', n.get_str_value()),
            "phone": lambda n : setattr(self, 'phone', n.get_str_value()),
            "secondaryName": lambda n : setattr(self, 'secondary_name', n.get_str_value()),
            "targetAudience": lambda n : setattr(self, 'target_audience', n.get_str_value()),
            "timeZoneId": lambda n : setattr(self, 'time_zone_id', n.get_str_value()),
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
        writer.write_object_value("address", self.address)
        writer.write_bool_value("automaticallyClearAppointmentSet", self.automatically_clear_appointment_set)
        writer.write_bool_value("automaticallyMarkAppointmentSet", self.automatically_mark_appointment_set)
        writer.write_bool_value("automaticallyMarkLeadsCalled", self.automatically_mark_leads_called)
        writer.write_bool_value("automaticallyMarkLeadsMessaged", self.automatically_mark_leads_messaged)
        writer.write_str_value("calledLeadStatusId", self.called_lead_status_id)
        writer.write_str_value("description", self.description)
        writer.write_int_value("duplicateLeadLookbackDays", self.duplicate_lead_lookback_days)
        writer.write_str_value("ein", self.ein)
        writer.write_collection_of_primitive_values("excludedStates", self.excluded_states)
        writer.write_bool_value("isYoungerThan90", self.is_younger_than90)
        writer.write_float_value("lowBalanceWarningThreshold", self.low_balance_warning_threshold)
        writer.write_str_value("messagedLeadStatusId", self.messaged_lead_status_id)
        writer.write_str_value("name", self.name)
        writer.write_collection_of_primitive_values("nextCallExcludedStatusIds", self.next_call_excluded_status_ids)
        writer.write_collection_of_primitive_values("nextCallExcludedTagIds", self.next_call_excluded_tag_ids)
        writer.write_collection_of_primitive_values("nextCallIncludedStatusIds", self.next_call_included_status_ids)
        writer.write_str_value("offer", self.offer)
        writer.write_str_value("phone", self.phone)
        writer.write_str_value("secondaryName", self.secondary_name)
        writer.write_str_value("targetAudience", self.target_audience)
        writer.write_str_value("timeZoneId", self.time_zone_id)
        writer.write_str_value("vertical", self.vertical)
        writer.write_str_value("website", self.website)
        writer.write_additional_data_value(self.additional_data)
    

