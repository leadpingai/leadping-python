from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class CommunicationPerformancePoint(AdditionalDataHolder, Parsable):
    """
    Communication outcomes over a reporting interval. Missing samples produce a null rate or average.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The answeredCalls property
    answered_calls: Optional[int] = None
    # The automatedOptOuts property
    automated_opt_outs: Optional[int] = None
    # The averageCallSeconds property
    average_call_seconds: Optional[float] = None
    # The averageResponseSeconds property
    average_response_seconds: Optional[float] = None
    # The optOutPercent property
    opt_out_percent: Optional[float] = None
    # The optedOutLeads property
    opted_out_leads: Optional[int] = None
    # The replies property
    replies: Optional[int] = None
    # The startAt property
    start_at: Optional[datetime.datetime] = None
    # The textedLeads property
    texted_leads: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CommunicationPerformancePoint:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CommunicationPerformancePoint
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CommunicationPerformancePoint()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "answeredCalls": lambda n : setattr(self, 'answered_calls', n.get_int_value()),
            "automatedOptOuts": lambda n : setattr(self, 'automated_opt_outs', n.get_int_value()),
            "averageCallSeconds": lambda n : setattr(self, 'average_call_seconds', n.get_float_value()),
            "averageResponseSeconds": lambda n : setattr(self, 'average_response_seconds', n.get_float_value()),
            "optOutPercent": lambda n : setattr(self, 'opt_out_percent', n.get_float_value()),
            "optedOutLeads": lambda n : setattr(self, 'opted_out_leads', n.get_int_value()),
            "replies": lambda n : setattr(self, 'replies', n.get_int_value()),
            "startAt": lambda n : setattr(self, 'start_at', n.get_datetime_value()),
            "textedLeads": lambda n : setattr(self, 'texted_leads', n.get_int_value()),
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
        writer.write_int_value("answeredCalls", self.answered_calls)
        writer.write_int_value("automatedOptOuts", self.automated_opt_outs)
        writer.write_float_value("averageCallSeconds", self.average_call_seconds)
        writer.write_float_value("averageResponseSeconds", self.average_response_seconds)
        writer.write_float_value("optOutPercent", self.opt_out_percent)
        writer.write_int_value("optedOutLeads", self.opted_out_leads)
        writer.write_int_value("replies", self.replies)
        writer.write_datetime_value("startAt", self.start_at)
        writer.write_int_value("textedLeads", self.texted_leads)
        writer.write_additional_data_value(self.additional_data)
    

