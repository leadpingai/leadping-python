from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

@dataclass
class AppointmentRequest(AdditionalDataHolder, Parsable):
    """
    Creates or reschedules an agent's callback appointment.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Identifier of the assigned to user.
    assigned_to_user_id: Optional[str] = None
    # Reuse this identifier when retrying the same booking. It applies only to creation.
    creation_id: Optional[UUID] = None
    # Timestamp for end on the appointment.
    end_at: Optional[datetime.datetime] = None
    # Revision the caller expects when applying this change.
    expected_revision: Optional[int] = None
    # Identifier of the lead.
    lead_id: Optional[str] = None
    # Notes.
    notes: Optional[str] = None
    # Confirms a manual booking despite an external calendar conflict.
    override_google_busy: Optional[bool] = None
    # Timestamp for start on the appointment.
    start_at: Optional[datetime.datetime] = None
    # Time zone identifier used to interpret local times.
    time_zone_id: Optional[str] = None
    # Title for the appointment.
    title: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AppointmentRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AppointmentRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AppointmentRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "assignedToUserId": lambda n : setattr(self, 'assigned_to_user_id', n.get_str_value()),
            "creationId": lambda n : setattr(self, 'creation_id', n.get_uuid_value()),
            "endAt": lambda n : setattr(self, 'end_at', n.get_datetime_value()),
            "expectedRevision": lambda n : setattr(self, 'expected_revision', n.get_int_value()),
            "leadId": lambda n : setattr(self, 'lead_id', n.get_str_value()),
            "notes": lambda n : setattr(self, 'notes', n.get_str_value()),
            "overrideGoogleBusy": lambda n : setattr(self, 'override_google_busy', n.get_bool_value()),
            "startAt": lambda n : setattr(self, 'start_at', n.get_datetime_value()),
            "timeZoneId": lambda n : setattr(self, 'time_zone_id', n.get_str_value()),
            "title": lambda n : setattr(self, 'title', n.get_str_value()),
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
        writer.write_str_value("assignedToUserId", self.assigned_to_user_id)
        writer.write_uuid_value("creationId", self.creation_id)
        writer.write_datetime_value("endAt", self.end_at)
        writer.write_int_value("expectedRevision", self.expected_revision)
        writer.write_str_value("leadId", self.lead_id)
        writer.write_str_value("notes", self.notes)
        writer.write_bool_value("overrideGoogleBusy", self.override_google_busy)
        writer.write_datetime_value("startAt", self.start_at)
        writer.write_str_value("timeZoneId", self.time_zone_id)
        writer.write_str_value("title", self.title)
        writer.write_additional_data_value(self.additional_data)
    

