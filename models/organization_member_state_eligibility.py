from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class OrganizationMemberStateEligibility(AdditionalDataHolder, Parsable):
    """
    Defines the states an organization member can work; this is not verification of professional licensing.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Whether all states are eligible, subject to organization and source restrictions.
    all_states: Optional[bool] = None
    # Allowed state abbreviations when all states is false. An empty list permits no states.
    allowed_states: Optional[list[str]] = None
    # Contact-address states this member cannot be assigned or contact, in either eligibility mode.
    excluded_states: Optional[list[str]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> OrganizationMemberStateEligibility:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: OrganizationMemberStateEligibility
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return OrganizationMemberStateEligibility()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "allStates": lambda n : setattr(self, 'all_states', n.get_bool_value()),
            "allowedStates": lambda n : setattr(self, 'allowed_states', n.get_collection_of_primitive_values(str)),
            "excludedStates": lambda n : setattr(self, 'excluded_states', n.get_collection_of_primitive_values(str)),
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
        writer.write_bool_value("allStates", self.all_states)
        writer.write_collection_of_primitive_values("allowedStates", self.allowed_states)
        writer.write_collection_of_primitive_values("excludedStates", self.excluded_states)
        writer.write_additional_data_value(self.additional_data)
    

