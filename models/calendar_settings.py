from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .calendar_choice import CalendarChoice

@dataclass
class CalendarSettings(AdditionalDataHolder, Parsable):
    """
    Google Calendar connection status, appointment destination and calendars checked for scheduling conflicts.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The calendars property
    calendars: Optional[list[CalendarChoice]] = None
    # The check property
    check: Optional[list[str]] = None
    # The configured property
    configured: Optional[bool] = None
    # The connected property
    connected: Optional[bool] = None
    # The destination property
    destination: Optional[str] = None
    # The needsAttention property
    needs_attention: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CalendarSettings:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CalendarSettings
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CalendarSettings()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .calendar_choice import CalendarChoice

        from .calendar_choice import CalendarChoice

        fields: dict[str, Callable[[Any], None]] = {
            "calendars": lambda n : setattr(self, 'calendars', n.get_collection_of_object_values(CalendarChoice)),
            "check": lambda n : setattr(self, 'check', n.get_collection_of_primitive_values(str)),
            "configured": lambda n : setattr(self, 'configured', n.get_bool_value()),
            "connected": lambda n : setattr(self, 'connected', n.get_bool_value()),
            "destination": lambda n : setattr(self, 'destination', n.get_str_value()),
            "needsAttention": lambda n : setattr(self, 'needs_attention', n.get_bool_value()),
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
        writer.write_collection_of_object_values("calendars", self.calendars)
        writer.write_collection_of_primitive_values("check", self.check)
        writer.write_bool_value("configured", self.configured)
        writer.write_bool_value("connected", self.connected)
        writer.write_str_value("destination", self.destination)
        writer.write_bool_value("needsAttention", self.needs_attention)
        writer.write_additional_data_value(self.additional_data)
    

