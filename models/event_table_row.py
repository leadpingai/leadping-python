from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .event_table_row_selection_reason import EventTableRow_selectionReason
    from .event_table_row_status import EventTableRow_status
    from .event_table_row_traffic_type import EventTableRow_trafficType
    from .event_timeline_type import EventTimelineType
    from .message_media_attachment import MessageMediaAttachment
    from .tag_summary import TagSummary

@dataclass
class EventTableRow(AdditionalDataHolder, Parsable):
    """
    Summarizes event timeline data in paginated and searchable results.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Display name for the person or system that created this event timeline table row.
    actor_display_name: Optional[str] = None
    # Email address for the person who created this event timeline table row.
    actor_email: Optional[str] = None
    # The lead who performed this action.
    actor_lead_id: Optional[str] = None
    # User ID for the person or system that created this event timeline table row.
    actor_user_id: Optional[str] = None
    # Name of the automation associated with this event.
    automation_name: Optional[str] = None
    # Customer-visible outcome of the associated automation run.
    automation_outcome: Optional[str] = None
    # Automation run ID opened from this automation event.
    automation_run_id: Optional[str] = None
    # Customer-visible reason a text step failed or was skipped in the associated automation run.
    automation_text_failure: Optional[str] = None
    # Whether the automated text was skipped before sending.
    automation_text_skipped: Optional[bool] = None
    # Monetary amount billed for this Leadping communication or transaction.
    billable_amount: Optional[float] = None
    # Billing state for this communication, charge, or transaction.
    billing_status: Optional[str] = None
    # UTC timestamp when Leadping blocked this communication.
    blocked_at: Optional[datetime.datetime] = None
    # Archived conversation audio available through the protected files endpoint.
    call_recording_file_id: Optional[str] = None
    # Messaging campaign identifier associated with this event timeline table row.
    campaign_id: Optional[str] = None
    # Whether the current user authored this editable note.
    can_edit_note: Optional[bool] = None
    # Reason this delivery, run, or request was canceled.
    cancel_reason: Optional[str] = None
    # UTC timestamp when this delivery or workflow was canceled.
    canceled_at: Optional[datetime.datetime] = None
    # Compliance action applied to this message, lead, or sender.
    compliance_action: Optional[str] = None
    # Conversation ID that links this event timeline table row to the Leadping inbox thread.
    conversation_id: Optional[str] = None
    # UTC timestamp when this event timeline table row was created.
    created_at: Optional[datetime.datetime] = None
    # Display name or identifier for the person or system that created this event timeline table row.
    created_by: Optional[str] = None
    # UTC timestamp when the provider confirmed delivery.
    delivered_at: Optional[datetime.datetime] = None
    # Human-readable description that explains this event timeline table row to API users.
    description: Optional[str] = None
    # Communication direction for this event timeline table row, such as inbound or outbound.
    direction: Optional[str] = None
    # Confirmed call talk time in seconds, when available.
    duration_seconds: Optional[int] = None
    # Machine-readable error code returned while processing this event timeline table row.
    error_code: Optional[str] = None
    # High-level category used to group this Leadping event.
    event_category: Optional[str] = None
    # Event type used to classify this timeline, SMS, call, or automation event.
    event_type: Optional[str] = None
    # UTC timestamp when processing failed for this event timeline table row.
    failed_at: Optional[datetime.datetime] = None
    # Sender phone number used for this communication.
    from_phone_number: Optional[str] = None
    # Sender phone number ID used for this outbound SMS or call.
    from_phone_number_id: Optional[str] = None
    # Unique Leadping identifier for this event timeline table row.
    id: Optional[str] = None
    # Whether automation initiated this event.
    is_automated: Optional[bool] = None
    # Whether the scheduled send is waiting for spending capacity to reset.
    is_budget_delayed: Optional[bool] = None
    # Whether this record belongs to demo data.
    is_demo: Optional[bool] = None
    # Whether another submission matched this existing lead.
    is_duplicate_submission: Optional[bool] = None
    # Lead ID associated with this timeline event.
    lead_id: Optional[str] = None
    # Media attached to an MMS timeline event.
    media: Optional[list[MessageMediaAttachment]] = None
    # UTC timestamp when Leadping will retry this event timeline table row.
    next_retry_at: Optional[datetime.datetime] = None
    # Whether the note has been edited.
    note_edited: Optional[bool] = None
    # Phone number ID selected for outbound delivery.
    outbound_phone_number_id: Optional[str] = None
    # UTC timestamp when Leadping queued this event timeline table row for processing.
    queued_at: Optional[datetime.datetime] = None
    # UTC timestamp when Leadping received this inbound event or message.
    received_at: Optional[datetime.datetime] = None
    # Related entity ID connected to this event or notification.
    related_entity_id: Optional[str] = None
    # Related entity type connected to this event or notification.
    related_entity_type: Optional[str] = None
    # Number of retry attempts already made for this event timeline table row.
    retry_count: Optional[int] = None
    # UTC timestamp when the related delivery or workflow action is scheduled to run.
    scheduled_for: Optional[datetime.datetime] = None
    # Reason Leadping scheduled this delivery for a later time.
    scheduled_reason: Optional[str] = None
    # Explains why Leadping selected, rejected, or substituted an outgoing caller or messaging number.
    selection_reason: Optional[EventTableRow_selectionReason] = None
    # UTC timestamp when Leadping began sending this message.
    sending_started_at: Optional[datetime.datetime] = None
    # UTC timestamp when Leadping sent this message to the provider.
    sent_at: Optional[datetime.datetime] = None
    # Lead source ID used for event attribution.
    source_id: Optional[str] = None
    # Provides the customer-facing outcome shown for an item in a lead or conversation timeline.
    status: Optional[EventTableRow_status] = None
    # Human-readable reason explaining the current status of this event timeline table row.
    status_reason: Optional[str] = None
    # Short human-readable summary of this event timeline table row for lists, timelines, and notifications.
    summary: Optional[str] = None
    # Tags affected by this event, including their display colors.
    tags: Optional[list[TagSummary]] = None
    # Timeline category used to group events for display and filtering.
    timeline_category: Optional[str] = None
    # Classifies the kind of activity displayed in a lead or conversation event timeline.
    timeline_type: Optional[EventTimelineType] = None
    # Recipient phone number used for this communication.
    to_phone_number: Optional[str] = None
    # Classifies messaging traffic by conversational, informational, marketing, or other compliance-relevant purpose.
    traffic_type: Optional[EventTableRow_trafficType] = None
    # UTC timestamp when the provider marked the message undeliverable.
    undeliverable_at: Optional[datetime.datetime] = None
    # Playable recording URL for voicemail events.
    voicemail_url: Optional[str] = None
    # Indicates whether a user manually overrode Leadping's automatic number selection for this event timeline table row.
    was_manually_overridden: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> EventTableRow:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: EventTableRow
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return EventTableRow()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .event_table_row_selection_reason import EventTableRow_selectionReason
        from .event_table_row_status import EventTableRow_status
        from .event_table_row_traffic_type import EventTableRow_trafficType
        from .event_timeline_type import EventTimelineType
        from .message_media_attachment import MessageMediaAttachment
        from .tag_summary import TagSummary

        from .event_table_row_selection_reason import EventTableRow_selectionReason
        from .event_table_row_status import EventTableRow_status
        from .event_table_row_traffic_type import EventTableRow_trafficType
        from .event_timeline_type import EventTimelineType
        from .message_media_attachment import MessageMediaAttachment
        from .tag_summary import TagSummary

        fields: dict[str, Callable[[Any], None]] = {
            "actorDisplayName": lambda n : setattr(self, 'actor_display_name', n.get_str_value()),
            "actorEmail": lambda n : setattr(self, 'actor_email', n.get_str_value()),
            "actorLeadId": lambda n : setattr(self, 'actor_lead_id', n.get_str_value()),
            "actorUserId": lambda n : setattr(self, 'actor_user_id', n.get_str_value()),
            "automationName": lambda n : setattr(self, 'automation_name', n.get_str_value()),
            "automationOutcome": lambda n : setattr(self, 'automation_outcome', n.get_str_value()),
            "automationRunId": lambda n : setattr(self, 'automation_run_id', n.get_str_value()),
            "automationTextFailure": lambda n : setattr(self, 'automation_text_failure', n.get_str_value()),
            "automationTextSkipped": lambda n : setattr(self, 'automation_text_skipped', n.get_bool_value()),
            "billableAmount": lambda n : setattr(self, 'billable_amount', n.get_float_value()),
            "billingStatus": lambda n : setattr(self, 'billing_status', n.get_str_value()),
            "blockedAt": lambda n : setattr(self, 'blocked_at', n.get_datetime_value()),
            "callRecordingFileId": lambda n : setattr(self, 'call_recording_file_id', n.get_str_value()),
            "campaignId": lambda n : setattr(self, 'campaign_id', n.get_str_value()),
            "canEditNote": lambda n : setattr(self, 'can_edit_note', n.get_bool_value()),
            "cancelReason": lambda n : setattr(self, 'cancel_reason', n.get_str_value()),
            "canceledAt": lambda n : setattr(self, 'canceled_at', n.get_datetime_value()),
            "complianceAction": lambda n : setattr(self, 'compliance_action', n.get_str_value()),
            "conversationId": lambda n : setattr(self, 'conversation_id', n.get_str_value()),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "createdBy": lambda n : setattr(self, 'created_by', n.get_str_value()),
            "deliveredAt": lambda n : setattr(self, 'delivered_at', n.get_datetime_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "direction": lambda n : setattr(self, 'direction', n.get_str_value()),
            "durationSeconds": lambda n : setattr(self, 'duration_seconds', n.get_int_value()),
            "errorCode": lambda n : setattr(self, 'error_code', n.get_str_value()),
            "eventCategory": lambda n : setattr(self, 'event_category', n.get_str_value()),
            "eventType": lambda n : setattr(self, 'event_type', n.get_str_value()),
            "failedAt": lambda n : setattr(self, 'failed_at', n.get_datetime_value()),
            "fromPhoneNumber": lambda n : setattr(self, 'from_phone_number', n.get_str_value()),
            "fromPhoneNumberId": lambda n : setattr(self, 'from_phone_number_id', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "isAutomated": lambda n : setattr(self, 'is_automated', n.get_bool_value()),
            "isBudgetDelayed": lambda n : setattr(self, 'is_budget_delayed', n.get_bool_value()),
            "isDemo": lambda n : setattr(self, 'is_demo', n.get_bool_value()),
            "isDuplicateSubmission": lambda n : setattr(self, 'is_duplicate_submission', n.get_bool_value()),
            "leadId": lambda n : setattr(self, 'lead_id', n.get_str_value()),
            "media": lambda n : setattr(self, 'media', n.get_collection_of_object_values(MessageMediaAttachment)),
            "nextRetryAt": lambda n : setattr(self, 'next_retry_at', n.get_datetime_value()),
            "noteEdited": lambda n : setattr(self, 'note_edited', n.get_bool_value()),
            "outboundPhoneNumberId": lambda n : setattr(self, 'outbound_phone_number_id', n.get_str_value()),
            "queuedAt": lambda n : setattr(self, 'queued_at', n.get_datetime_value()),
            "receivedAt": lambda n : setattr(self, 'received_at', n.get_datetime_value()),
            "relatedEntityId": lambda n : setattr(self, 'related_entity_id', n.get_str_value()),
            "relatedEntityType": lambda n : setattr(self, 'related_entity_type', n.get_str_value()),
            "retryCount": lambda n : setattr(self, 'retry_count', n.get_int_value()),
            "scheduledFor": lambda n : setattr(self, 'scheduled_for', n.get_datetime_value()),
            "scheduledReason": lambda n : setattr(self, 'scheduled_reason', n.get_str_value()),
            "selectionReason": lambda n : setattr(self, 'selection_reason', n.get_enum_value(EventTableRow_selectionReason)),
            "sendingStartedAt": lambda n : setattr(self, 'sending_started_at', n.get_datetime_value()),
            "sentAt": lambda n : setattr(self, 'sent_at', n.get_datetime_value()),
            "sourceId": lambda n : setattr(self, 'source_id', n.get_str_value()),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(EventTableRow_status)),
            "statusReason": lambda n : setattr(self, 'status_reason', n.get_str_value()),
            "summary": lambda n : setattr(self, 'summary', n.get_str_value()),
            "tags": lambda n : setattr(self, 'tags', n.get_collection_of_object_values(TagSummary)),
            "timelineCategory": lambda n : setattr(self, 'timeline_category', n.get_str_value()),
            "timelineType": lambda n : setattr(self, 'timeline_type', n.get_enum_value(EventTimelineType)),
            "toPhoneNumber": lambda n : setattr(self, 'to_phone_number', n.get_str_value()),
            "trafficType": lambda n : setattr(self, 'traffic_type', n.get_enum_value(EventTableRow_trafficType)),
            "undeliverableAt": lambda n : setattr(self, 'undeliverable_at', n.get_datetime_value()),
            "voicemailUrl": lambda n : setattr(self, 'voicemail_url', n.get_str_value()),
            "wasManuallyOverridden": lambda n : setattr(self, 'was_manually_overridden', n.get_bool_value()),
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
        writer.write_str_value("actorDisplayName", self.actor_display_name)
        writer.write_str_value("actorEmail", self.actor_email)
        writer.write_str_value("actorLeadId", self.actor_lead_id)
        writer.write_str_value("actorUserId", self.actor_user_id)
        writer.write_str_value("automationName", self.automation_name)
        writer.write_str_value("automationOutcome", self.automation_outcome)
        writer.write_str_value("automationRunId", self.automation_run_id)
        writer.write_str_value("automationTextFailure", self.automation_text_failure)
        writer.write_bool_value("automationTextSkipped", self.automation_text_skipped)
        writer.write_float_value("billableAmount", self.billable_amount)
        writer.write_str_value("billingStatus", self.billing_status)
        writer.write_datetime_value("blockedAt", self.blocked_at)
        writer.write_str_value("callRecordingFileId", self.call_recording_file_id)
        writer.write_str_value("campaignId", self.campaign_id)
        writer.write_bool_value("canEditNote", self.can_edit_note)
        writer.write_str_value("cancelReason", self.cancel_reason)
        writer.write_datetime_value("canceledAt", self.canceled_at)
        writer.write_str_value("complianceAction", self.compliance_action)
        writer.write_str_value("conversationId", self.conversation_id)
        writer.write_datetime_value("createdAt", self.created_at)
        writer.write_str_value("createdBy", self.created_by)
        writer.write_datetime_value("deliveredAt", self.delivered_at)
        writer.write_str_value("description", self.description)
        writer.write_str_value("direction", self.direction)
        writer.write_int_value("durationSeconds", self.duration_seconds)
        writer.write_str_value("errorCode", self.error_code)
        writer.write_str_value("eventCategory", self.event_category)
        writer.write_str_value("eventType", self.event_type)
        writer.write_datetime_value("failedAt", self.failed_at)
        writer.write_str_value("fromPhoneNumber", self.from_phone_number)
        writer.write_str_value("fromPhoneNumberId", self.from_phone_number_id)
        writer.write_str_value("id", self.id)
        writer.write_bool_value("isAutomated", self.is_automated)
        writer.write_bool_value("isBudgetDelayed", self.is_budget_delayed)
        writer.write_bool_value("isDemo", self.is_demo)
        writer.write_bool_value("isDuplicateSubmission", self.is_duplicate_submission)
        writer.write_str_value("leadId", self.lead_id)
        writer.write_collection_of_object_values("media", self.media)
        writer.write_datetime_value("nextRetryAt", self.next_retry_at)
        writer.write_bool_value("noteEdited", self.note_edited)
        writer.write_str_value("outboundPhoneNumberId", self.outbound_phone_number_id)
        writer.write_datetime_value("queuedAt", self.queued_at)
        writer.write_datetime_value("receivedAt", self.received_at)
        writer.write_str_value("relatedEntityId", self.related_entity_id)
        writer.write_str_value("relatedEntityType", self.related_entity_type)
        writer.write_int_value("retryCount", self.retry_count)
        writer.write_datetime_value("scheduledFor", self.scheduled_for)
        writer.write_str_value("scheduledReason", self.scheduled_reason)
        writer.write_enum_value("selectionReason", self.selection_reason)
        writer.write_datetime_value("sendingStartedAt", self.sending_started_at)
        writer.write_datetime_value("sentAt", self.sent_at)
        writer.write_str_value("sourceId", self.source_id)
        writer.write_enum_value("status", self.status)
        writer.write_str_value("statusReason", self.status_reason)
        writer.write_str_value("summary", self.summary)
        writer.write_collection_of_object_values("tags", self.tags)
        writer.write_str_value("timelineCategory", self.timeline_category)
        writer.write_enum_value("timelineType", self.timeline_type)
        writer.write_str_value("toPhoneNumber", self.to_phone_number)
        writer.write_enum_value("trafficType", self.traffic_type)
        writer.write_datetime_value("undeliverableAt", self.undeliverable_at)
        writer.write_str_value("voicemailUrl", self.voicemail_url)
        writer.write_bool_value("wasManuallyOverridden", self.was_manually_overridden)
        writer.write_additional_data_value(self.additional_data)
    

