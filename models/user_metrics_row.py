from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .communication_performance import CommunicationPerformance
    from .customer_lead_outcomes import CustomerLeadOutcomes

@dataclass
class UserMetricsRow(AdditionalDataHolder, Parsable):
    """
    Outcomes for leads currently assigned to an organization user.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Name for the lead metrics row.
    name: Optional[str] = None
    # Current outcomes for non-deleted, non-demo leads created in the selected period.
    outcomes: Optional[CustomerLeadOutcomes] = None
    # Period totals and daily or weekly communication trends.
    performance: Optional[CommunicationPerformance] = None
    # Current outcomes for non-deleted, non-demo leads created in the selected period.
    previous_outcomes: Optional[CustomerLeadOutcomes] = None
    # Identifier of the user.
    user_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UserMetricsRow:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UserMetricsRow
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UserMetricsRow()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .communication_performance import CommunicationPerformance
        from .customer_lead_outcomes import CustomerLeadOutcomes

        from .communication_performance import CommunicationPerformance
        from .customer_lead_outcomes import CustomerLeadOutcomes

        fields: dict[str, Callable[[Any], None]] = {
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "outcomes": lambda n : setattr(self, 'outcomes', n.get_object_value(CustomerLeadOutcomes)),
            "performance": lambda n : setattr(self, 'performance', n.get_object_value(CommunicationPerformance)),
            "previousOutcomes": lambda n : setattr(self, 'previous_outcomes', n.get_object_value(CustomerLeadOutcomes)),
            "userId": lambda n : setattr(self, 'user_id', n.get_str_value()),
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
        writer.write_str_value("name", self.name)
        writer.write_object_value("outcomes", self.outcomes)
        writer.write_object_value("performance", self.performance)
        writer.write_object_value("previousOutcomes", self.previous_outcomes)
        writer.write_str_value("userId", self.user_id)
        writer.write_additional_data_value(self.additional_data)
    

