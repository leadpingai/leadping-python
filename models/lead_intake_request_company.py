from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .lead_company import LeadCompany

from .lead_company import LeadCompany

@dataclass
class LeadIntakeRequest_company(LeadCompany, Parsable):
    """
    Business information for the company represented by a lead contact.
    """
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> LeadIntakeRequest_company:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: LeadIntakeRequest_company
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return LeadIntakeRequest_company()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .lead_company import LeadCompany

        from .lead_company import LeadCompany

        fields: dict[str, Callable[[Any], None]] = {
        }
        super_fields = super().get_field_deserializers()
        fields.update(super_fields)
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        super().serialize(writer)
    

