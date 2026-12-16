from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .customer_lead_outcomes import CustomerLeadOutcomes

@dataclass
class AutomationMetricsRow(AdditionalDataHolder, Parsable):
    """
    Distinct leads reached by one automation in each period.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The automationId property
    automation_id: Optional[str] = None
    # Name for the lead metrics row.
    name: Optional[str] = None
    # Current outcomes for non-deleted, non-demo leads created in the selected period.
    outcomes: Optional[CustomerLeadOutcomes] = None
    # Current outcomes for non-deleted, non-demo leads created in the selected period.
    previous_outcomes: Optional[CustomerLeadOutcomes] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AutomationMetricsRow:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AutomationMetricsRow
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AutomationMetricsRow()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .customer_lead_outcomes import CustomerLeadOutcomes

        from .customer_lead_outcomes import CustomerLeadOutcomes

        fields: dict[str, Callable[[Any], None]] = {
            "automationId": lambda n : setattr(self, 'automation_id', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "outcomes": lambda n : setattr(self, 'outcomes', n.get_object_value(CustomerLeadOutcomes)),
            "previousOutcomes": lambda n : setattr(self, 'previous_outcomes', n.get_object_value(CustomerLeadOutcomes)),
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
        writer.write_str_value("automationId", self.automation_id)
        writer.write_str_value("name", self.name)
        writer.write_object_value("outcomes", self.outcomes)
        writer.write_object_value("previousOutcomes", self.previous_outcomes)
        writer.write_additional_data_value(self.additional_data)
    

