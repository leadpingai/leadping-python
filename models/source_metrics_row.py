from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .customer_lead_outcomes import CustomerLeadOutcomes

@dataclass
class SourceMetricsRow(AdditionalDataHolder, Parsable):
    """
    Selected-period intake and conversions attributed to one configured source.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Converted.
    converted: Optional[int] = None
    # Errors.
    errors: Optional[int] = None
    # Leads.
    leads: Optional[int] = None
    # Name for the lead metrics row.
    name: Optional[str] = None
    # Current outcomes for non-deleted, non-demo leads created in the selected period.
    outcomes: Optional[CustomerLeadOutcomes] = None
    # Current outcomes for non-deleted, non-demo leads created in the selected period.
    previous_outcomes: Optional[CustomerLeadOutcomes] = None
    # Identifier of the source.
    source_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SourceMetricsRow:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SourceMetricsRow
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SourceMetricsRow()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .customer_lead_outcomes import CustomerLeadOutcomes

        from .customer_lead_outcomes import CustomerLeadOutcomes

        fields: dict[str, Callable[[Any], None]] = {
            "converted": lambda n : setattr(self, 'converted', n.get_int_value()),
            "errors": lambda n : setattr(self, 'errors', n.get_int_value()),
            "leads": lambda n : setattr(self, 'leads', n.get_int_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "outcomes": lambda n : setattr(self, 'outcomes', n.get_object_value(CustomerLeadOutcomes)),
            "previousOutcomes": lambda n : setattr(self, 'previous_outcomes', n.get_object_value(CustomerLeadOutcomes)),
            "sourceId": lambda n : setattr(self, 'source_id', n.get_str_value()),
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
        writer.write_int_value("converted", self.converted)
        writer.write_int_value("errors", self.errors)
        writer.write_int_value("leads", self.leads)
        writer.write_str_value("name", self.name)
        writer.write_object_value("outcomes", self.outcomes)
        writer.write_object_value("previousOutcomes", self.previous_outcomes)
        writer.write_str_value("sourceId", self.source_id)
        writer.write_additional_data_value(self.additional_data)
    

