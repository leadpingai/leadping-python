from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .conversation_response_current_lead_status import ConversationResponse_currentLeadStatus
    from .conversation_response_phone_number import ConversationResponse_phoneNumber
    from .conversation_response_status import ConversationResponse_status

@dataclass
class ConversationResponse(AdditionalDataHolder, Parsable):
    """
    Describes conversation data returned by Leadping.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Phone number ID currently active for outbound delivery.
    active_outbound_phone_number_id: Optional[str] = None
    # Defines why a lead was removed from the active working pipeline.
    archive_reason: Optional[int] = None
    # UTC timestamp when this record was archived.
    archived_at: Optional[datetime.datetime] = None
    # The reason a conversation appears in the priority inbox.
    assigned_inbox_action: Optional[int] = None
    # The lead assignee used for inbox audience selection.
    assigned_to_user_id: Optional[str] = None
    # Names of the distinct automations in which this lead is currently enrolled.
    automation_names: Optional[list[str]] = None
    # Optional profile image URL explicitly associated with the lead.
    avatar_url: Optional[str] = None
    # Rep-selected time for the next call attempt.
    call_retry_at: Optional[datetime.datetime] = None
    # Current manual voice eligibility, including contact hours. Populated on individual conversation reads. Sender readiness and billing are checked when calling; null means eligibility has not been evaluated.
    can_call_now: Optional[bool] = None
    # Current manual SMS eligibility, including contact hours. Populated on individual conversation reads. Sender readiness and billing are checked when sending; null means eligibility has not been evaluated.
    can_text_now: Optional[bool] = None
    # Consent verification status of the associated lead; not a live call-readiness guarantee.
    compliance_status: Optional[str] = None
    # Summary schema for Leadping API current lead status change summary data used in dashboards and reports.
    current_lead_status: Optional[ConversationResponse_currentLeadStatus] = None
    # Next scheduled change requiring fresh server eligibility for this live row.
    eligibility_changes_at: Optional[datetime.datetime] = None
    # Call filters satisfied by this live row regardless of its winning priority action.
    eligible_call_actions: Optional[list[int]] = None
    # Email address used to resolve the lead's avatar when available.
    email: Optional[str] = None
    # Monotonic event boundary. Mark-read requests must send the version the reader observed.
    event_version: Optional[int] = None
    # First name of the lead, user, or contact represented by this conversation response.
    first_name: Optional[str] = None
    # Unique Leadping identifier for this conversation response.
    id: Optional[str] = None
    # The reason a conversation appears in the priority inbox.
    inbox_action: Optional[int] = None
    # Timestamp for inbox action assigned on the conversation.
    inbox_action_assigned_at: Optional[datetime.datetime] = None
    # Customer reply time, due time, or request time explaining the action.
    inbox_action_at: Optional[datetime.datetime] = None
    # Indicates whether the Leadping conversation has been archived.
    is_archived: Optional[bool] = None
    # Whether this record belongs to demo data.
    is_demo: Optional[bool] = None
    # Indicates whether the current user has unread activity in the conversation.
    is_unread: Optional[bool] = None
    # Timestamp for last agent reply on the conversation.
    last_agent_reply_at: Optional[datetime.datetime] = None
    # UTC timestamp when the most recent conversation event occurred.
    last_event_at: Optional[datetime.datetime] = None
    # Indicates that the most recent conversation activity is an internal note.
    last_event_is_internal_note: Optional[bool] = None
    # UTC timestamp of the latest inbound customer activity.
    last_inbound_at: Optional[datetime.datetime] = None
    # Identifier of the latest inbound activity when the source supplies one.
    last_inbound_event_id: Optional[str] = None
    # Preview of the latest inbound customer activity, preserved across outbound updates.
    last_inbound_snippet: Optional[str] = None
    # Last name of the lead, user, or contact represented by this conversation response.
    last_name: Optional[str] = None
    # Most recent message preview shown for the conversation.
    last_snippet: Optional[str] = None
    # Timestamp of the conversation activity shown in LastSnippet.
    last_snippet_at: Optional[datetime.datetime] = None
    # When the associated lead was created.
    lead_created_at: Optional[datetime.datetime] = None
    # Whether the associated lead is enabled for selection.
    lead_enabled: Optional[bool] = None
    # Lead ID associated with this inbox conversation.
    lead_id: Optional[str] = None
    # Lead's phone number used for conversation matching and outreach.
    lead_phone_number: Optional[str] = None
    # Whether a customer reply is awaiting a manual response or acknowledgement.
    needs_reply: Optional[bool] = None
    # Recommended next step to move this conversation response forward.
    next_step: Optional[str] = None
    # Phone number ID manually chosen to override automatic outbound selection.
    outbound_phone_number_override_id: Optional[str] = None
    # Extends an identifier-and-name resource reference with an optional string value used for display or selection metadata.
    phone_number: Optional[ConversationResponse_phoneNumber] = None
    # The reason a conversation appears in the priority inbox.
    priority_call_action: Optional[int] = None
    # Timestamp for priority call on the conversation.
    priority_call_at: Optional[datetime.datetime] = None
    # Priority label.
    priority_label: Optional[str] = None
    # Priority preview.
    priority_preview: Optional[str] = None
    # Monotonic inbound reply boundary used when marking a conversation handled.
    reply_version: Optional[int] = None
    # Defines the customer-facing operational status for an inbox conversation.
    status: Optional[ConversationResponse_status] = None
    # Human-readable reason explaining the current status of this conversation response.
    status_reason: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ConversationResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ConversationResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ConversationResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .conversation_response_current_lead_status import ConversationResponse_currentLeadStatus
        from .conversation_response_phone_number import ConversationResponse_phoneNumber
        from .conversation_response_status import ConversationResponse_status

        from .conversation_response_current_lead_status import ConversationResponse_currentLeadStatus
        from .conversation_response_phone_number import ConversationResponse_phoneNumber
        from .conversation_response_status import ConversationResponse_status

        fields: dict[str, Callable[[Any], None]] = {
            "activeOutboundPhoneNumberId": lambda n : setattr(self, 'active_outbound_phone_number_id', n.get_str_value()),
            "archiveReason": lambda n : setattr(self, 'archive_reason', n.get_int_value()),
            "archivedAt": lambda n : setattr(self, 'archived_at', n.get_datetime_value()),
            "assignedInboxAction": lambda n : setattr(self, 'assigned_inbox_action', n.get_int_value()),
            "assignedToUserId": lambda n : setattr(self, 'assigned_to_user_id', n.get_str_value()),
            "automationNames": lambda n : setattr(self, 'automation_names', n.get_collection_of_primitive_values(str)),
            "avatarUrl": lambda n : setattr(self, 'avatar_url', n.get_str_value()),
            "callRetryAt": lambda n : setattr(self, 'call_retry_at', n.get_datetime_value()),
            "canCallNow": lambda n : setattr(self, 'can_call_now', n.get_bool_value()),
            "canTextNow": lambda n : setattr(self, 'can_text_now', n.get_bool_value()),
            "complianceStatus": lambda n : setattr(self, 'compliance_status', n.get_str_value()),
            "currentLeadStatus": lambda n : setattr(self, 'current_lead_status', n.get_object_value(ConversationResponse_currentLeadStatus)),
            "eligibilityChangesAt": lambda n : setattr(self, 'eligibility_changes_at', n.get_datetime_value()),
            "eligibleCallActions": lambda n : setattr(self, 'eligible_call_actions', n.get_collection_of_primitive_values(int)),
            "email": lambda n : setattr(self, 'email', n.get_str_value()),
            "eventVersion": lambda n : setattr(self, 'event_version', n.get_int_value()),
            "firstName": lambda n : setattr(self, 'first_name', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "inboxAction": lambda n : setattr(self, 'inbox_action', n.get_int_value()),
            "inboxActionAssignedAt": lambda n : setattr(self, 'inbox_action_assigned_at', n.get_datetime_value()),
            "inboxActionAt": lambda n : setattr(self, 'inbox_action_at', n.get_datetime_value()),
            "isArchived": lambda n : setattr(self, 'is_archived', n.get_bool_value()),
            "isDemo": lambda n : setattr(self, 'is_demo', n.get_bool_value()),
            "isUnread": lambda n : setattr(self, 'is_unread', n.get_bool_value()),
            "lastAgentReplyAt": lambda n : setattr(self, 'last_agent_reply_at', n.get_datetime_value()),
            "lastEventAt": lambda n : setattr(self, 'last_event_at', n.get_datetime_value()),
            "lastEventIsInternalNote": lambda n : setattr(self, 'last_event_is_internal_note', n.get_bool_value()),
            "lastInboundAt": lambda n : setattr(self, 'last_inbound_at', n.get_datetime_value()),
            "lastInboundEventId": lambda n : setattr(self, 'last_inbound_event_id', n.get_str_value()),
            "lastInboundSnippet": lambda n : setattr(self, 'last_inbound_snippet', n.get_str_value()),
            "lastName": lambda n : setattr(self, 'last_name', n.get_str_value()),
            "lastSnippet": lambda n : setattr(self, 'last_snippet', n.get_str_value()),
            "lastSnippetAt": lambda n : setattr(self, 'last_snippet_at', n.get_datetime_value()),
            "leadCreatedAt": lambda n : setattr(self, 'lead_created_at', n.get_datetime_value()),
            "leadEnabled": lambda n : setattr(self, 'lead_enabled', n.get_bool_value()),
            "leadId": lambda n : setattr(self, 'lead_id', n.get_str_value()),
            "leadPhoneNumber": lambda n : setattr(self, 'lead_phone_number', n.get_str_value()),
            "needsReply": lambda n : setattr(self, 'needs_reply', n.get_bool_value()),
            "nextStep": lambda n : setattr(self, 'next_step', n.get_str_value()),
            "outboundPhoneNumberOverrideId": lambda n : setattr(self, 'outbound_phone_number_override_id', n.get_str_value()),
            "phoneNumber": lambda n : setattr(self, 'phone_number', n.get_object_value(ConversationResponse_phoneNumber)),
            "priorityCallAction": lambda n : setattr(self, 'priority_call_action', n.get_int_value()),
            "priorityCallAt": lambda n : setattr(self, 'priority_call_at', n.get_datetime_value()),
            "priorityLabel": lambda n : setattr(self, 'priority_label', n.get_str_value()),
            "priorityPreview": lambda n : setattr(self, 'priority_preview', n.get_str_value()),
            "replyVersion": lambda n : setattr(self, 'reply_version', n.get_int_value()),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(ConversationResponse_status)),
            "statusReason": lambda n : setattr(self, 'status_reason', n.get_str_value()),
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
        writer.write_str_value("activeOutboundPhoneNumberId", self.active_outbound_phone_number_id)
        writer.write_int_value("archiveReason", self.archive_reason)
        writer.write_datetime_value("archivedAt", self.archived_at)
        writer.write_int_value("assignedInboxAction", self.assigned_inbox_action)
        writer.write_str_value("assignedToUserId", self.assigned_to_user_id)
        writer.write_collection_of_primitive_values("automationNames", self.automation_names)
        writer.write_str_value("avatarUrl", self.avatar_url)
        writer.write_datetime_value("callRetryAt", self.call_retry_at)
        writer.write_bool_value("canCallNow", self.can_call_now)
        writer.write_bool_value("canTextNow", self.can_text_now)
        writer.write_str_value("complianceStatus", self.compliance_status)
        writer.write_object_value("currentLeadStatus", self.current_lead_status)
        writer.write_datetime_value("eligibilityChangesAt", self.eligibility_changes_at)
        writer.write_collection_of_primitive_values("eligibleCallActions", self.eligible_call_actions)
        writer.write_str_value("email", self.email)
        writer.write_int_value("eventVersion", self.event_version)
        writer.write_str_value("firstName", self.first_name)
        writer.write_str_value("id", self.id)
        writer.write_int_value("inboxAction", self.inbox_action)
        writer.write_datetime_value("inboxActionAssignedAt", self.inbox_action_assigned_at)
        writer.write_datetime_value("inboxActionAt", self.inbox_action_at)
        writer.write_bool_value("isArchived", self.is_archived)
        writer.write_bool_value("isDemo", self.is_demo)
        writer.write_bool_value("isUnread", self.is_unread)
        writer.write_datetime_value("lastAgentReplyAt", self.last_agent_reply_at)
        writer.write_datetime_value("lastEventAt", self.last_event_at)
        writer.write_bool_value("lastEventIsInternalNote", self.last_event_is_internal_note)
        writer.write_datetime_value("lastInboundAt", self.last_inbound_at)
        writer.write_str_value("lastInboundEventId", self.last_inbound_event_id)
        writer.write_str_value("lastInboundSnippet", self.last_inbound_snippet)
        writer.write_str_value("lastName", self.last_name)
        writer.write_str_value("lastSnippet", self.last_snippet)
        writer.write_datetime_value("lastSnippetAt", self.last_snippet_at)
        writer.write_datetime_value("leadCreatedAt", self.lead_created_at)
        writer.write_bool_value("leadEnabled", self.lead_enabled)
        writer.write_str_value("leadId", self.lead_id)
        writer.write_str_value("leadPhoneNumber", self.lead_phone_number)
        writer.write_bool_value("needsReply", self.needs_reply)
        writer.write_str_value("nextStep", self.next_step)
        writer.write_str_value("outboundPhoneNumberOverrideId", self.outbound_phone_number_override_id)
        writer.write_object_value("phoneNumber", self.phone_number)
        writer.write_int_value("priorityCallAction", self.priority_call_action)
        writer.write_datetime_value("priorityCallAt", self.priority_call_at)
        writer.write_str_value("priorityLabel", self.priority_label)
        writer.write_str_value("priorityPreview", self.priority_preview)
        writer.write_int_value("replyVersion", self.reply_version)
        writer.write_enum_value("status", self.status)
        writer.write_str_value("statusReason", self.status_reason)
        writer.write_additional_data_value(self.additional_data)
    

