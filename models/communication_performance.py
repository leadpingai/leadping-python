from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .communication_performance_point import CommunicationPerformancePoint

@dataclass
class CommunicationPerformance(AdditionalDataHolder, Parsable):
    """
    Period totals and daily or weekly communication trends.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Communication outcomes over a reporting interval. Missing samples produce a null rate or average.
    total: Optional[CommunicationPerformancePoint] = None
    # The trend property
    trend: Optional[list[CommunicationPerformancePoint]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CommunicationPerformance:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CommunicationPerformance
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CommunicationPerformance()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .communication_performance_point import CommunicationPerformancePoint

        from .communication_performance_point import CommunicationPerformancePoint

        fields: dict[str, Callable[[Any], None]] = {
            "total": lambda n : setattr(self, 'total', n.get_object_value(CommunicationPerformancePoint)),
            "trend": lambda n : setattr(self, 'trend', n.get_collection_of_object_values(CommunicationPerformancePoint)),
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
        writer.write_object_value("total", self.total)
        writer.write_collection_of_object_values("trend", self.trend)
        writer.write_additional_data_value(self.additional_data)
    

