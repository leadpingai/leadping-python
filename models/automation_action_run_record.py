from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .automation_action_run_record_sms_delivery import AutomationActionRunRecord_smsDelivery

@dataclass
class AutomationActionRunRecord(AdditionalDataHolder, Parsable):
    """
    History record schema for Leadping API automation action run record data exposed in automation and audit views.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Automation action ID executed or evaluated by this automation action run record.
    action_id: Optional[str] = None
    # Automation action type, such as send SMS or create task.
    action_type: Optional[str] = None
    # Automation run ID connected to this action or event record.
    automation_run_id: Optional[str] = None
    # UTC timestamp when processing completed for this automation action run record.
    completed_at: Optional[datetime.datetime] = None
    # UTC timestamp when processing failed for this automation action run record.
    failed_at: Optional[datetime.datetime] = None
    # Machine-readable failure code for troubleshooting this automation action run record.
    failure_code: Optional[str] = None
    # Unique Leadping identifier for this automation action run record.
    id: Optional[str] = None
    # Organization message template used for this SMS.
    message_template_id: Optional[str] = None
    # UTC timestamp when Leadping will retry this automation action run record.
    next_retry_at: Optional[datetime.datetime] = None
    # Sort order used to evaluate or display this automation action run record.
    order: Optional[int] = None
    # Number of processing attempts made for this workflow or delivery request.
    processing_attempts: Optional[int] = None
    # Indicates reply timed out for the automation action run record.
    reply_timed_out: Optional[bool] = None
    # UTC timestamp when this automation action run record was scheduled.
    scheduled_at: Optional[datetime.datetime] = None
    # Connection selected by a control-flow action such as a weighted random split.
    selected_connection_id: Optional[str] = None
    # Delivery outcome of the persisted SMS. Workflow steps advance on command acceptance, without waiting for delivery.
    sms_delivery: Optional[AutomationActionRunRecord_smsDelivery] = None
    # Last instant at which an SMS reply can resume this action.
    sms_reply_deadline: Optional[datetime.datetime] = None
    # UTC timestamp when processing started for this automation action run record.
    started_at: Optional[datetime.datetime] = None
    # Current lifecycle status for this automation action run record in the Leadping API.
    status: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AutomationActionRunRecord:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AutomationActionRunRecord
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AutomationActionRunRecord()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .automation_action_run_record_sms_delivery import AutomationActionRunRecord_smsDelivery

        from .automation_action_run_record_sms_delivery import AutomationActionRunRecord_smsDelivery

        fields: dict[str, Callable[[Any], None]] = {
            "actionId": lambda n : setattr(self, 'action_id', n.get_str_value()),
            "actionType": lambda n : setattr(self, 'action_type', n.get_str_value()),
            "automationRunId": lambda n : setattr(self, 'automation_run_id', n.get_str_value()),
            "completedAt": lambda n : setattr(self, 'completed_at', n.get_datetime_value()),
            "failedAt": lambda n : setattr(self, 'failed_at', n.get_datetime_value()),
            "failureCode": lambda n : setattr(self, 'failure_code', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "messageTemplateId": lambda n : setattr(self, 'message_template_id', n.get_str_value()),
            "nextRetryAt": lambda n : setattr(self, 'next_retry_at', n.get_datetime_value()),
            "order": lambda n : setattr(self, 'order', n.get_int_value()),
            "processingAttempts": lambda n : setattr(self, 'processing_attempts', n.get_int_value()),
            "replyTimedOut": lambda n : setattr(self, 'reply_timed_out', n.get_bool_value()),
            "scheduledAt": lambda n : setattr(self, 'scheduled_at', n.get_datetime_value()),
            "selectedConnectionId": lambda n : setattr(self, 'selected_connection_id', n.get_str_value()),
            "smsDelivery": lambda n : setattr(self, 'sms_delivery', n.get_object_value(AutomationActionRunRecord_smsDelivery)),
            "smsReplyDeadline": lambda n : setattr(self, 'sms_reply_deadline', n.get_datetime_value()),
            "startedAt": lambda n : setattr(self, 'started_at', n.get_datetime_value()),
            "status": lambda n : setattr(self, 'status', n.get_str_value()),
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
        writer.write_str_value("actionId", self.action_id)
        writer.write_str_value("actionType", self.action_type)
        writer.write_str_value("automationRunId", self.automation_run_id)
        writer.write_datetime_value("completedAt", self.completed_at)
        writer.write_datetime_value("failedAt", self.failed_at)
        writer.write_str_value("failureCode", self.failure_code)
        writer.write_str_value("id", self.id)
        writer.write_str_value("messageTemplateId", self.message_template_id)
        writer.write_datetime_value("nextRetryAt", self.next_retry_at)
        writer.write_int_value("order", self.order)
        writer.write_int_value("processingAttempts", self.processing_attempts)
        writer.write_bool_value("replyTimedOut", self.reply_timed_out)
        writer.write_datetime_value("scheduledAt", self.scheduled_at)
        writer.write_str_value("selectedConnectionId", self.selected_connection_id)
        writer.write_object_value("smsDelivery", self.sms_delivery)
        writer.write_datetime_value("smsReplyDeadline", self.sms_reply_deadline)
        writer.write_datetime_value("startedAt", self.started_at)
        writer.write_str_value("status", self.status)
        writer.write_additional_data_value(self.additional_data)
    

