from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class PossibleDuplicateLead(AdditionalDataHolder, Parsable):
    """
    An intake match. Earlier lead details are supplied only when visible to the viewer.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Identifier of the lead.
    lead_id: Optional[str] = None
    # When the possible duplicate lead was received.
    received_at: Optional[datetime.datetime] = None
    # Source name.
    source_name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PossibleDuplicateLead:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PossibleDuplicateLead
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PossibleDuplicateLead()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "leadId": lambda n : setattr(self, 'lead_id', n.get_str_value()),
            "receivedAt": lambda n : setattr(self, 'received_at', n.get_datetime_value()),
            "sourceName": lambda n : setattr(self, 'source_name', n.get_str_value()),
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
        writer.write_str_value("leadId", self.lead_id)
        writer.write_datetime_value("receivedAt", self.received_at)
        writer.write_str_value("sourceName", self.source_name)
        writer.write_additional_data_value(self.additional_data)
    

