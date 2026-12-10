from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class MessageTemplateMetricsRow(AdditionalDataHolder, Parsable):
    """
    Provider-accepted sends and attributed prospect replies for one template.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Median minutes from an accepted send to its first attributed reply, or null for no replies.
    median_reply_minutes: Optional[float] = None
    # The current template name or its recorded name for a deleted template.
    name: Optional[str] = None
    # Sends followed by a prospect reply within seven days and before another accepted send.
    replied: Optional[int] = None
    # Provider-accepted template sends during the reporting period.
    sent: Optional[int] = None
    # The identifier of the message template used for the send.
    template_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> MessageTemplateMetricsRow:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: MessageTemplateMetricsRow
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return MessageTemplateMetricsRow()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "medianReplyMinutes": lambda n : setattr(self, 'median_reply_minutes', n.get_float_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "replied": lambda n : setattr(self, 'replied', n.get_int_value()),
            "sent": lambda n : setattr(self, 'sent', n.get_int_value()),
            "templateId": lambda n : setattr(self, 'template_id', n.get_str_value()),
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
        writer.write_float_value("medianReplyMinutes", self.median_reply_minutes)
        writer.write_str_value("name", self.name)
        writer.write_int_value("replied", self.replied)
        writer.write_int_value("sent", self.sent)
        writer.write_str_value("templateId", self.template_id)
        writer.write_additional_data_value(self.additional_data)
    

