from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class SourceRequest(AdditionalDataHolder, Parsable):
    """
    Defines the fields clients can send when working with lead source.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Whether to validate consent certificates during intake. Skipped validation leaves consent unverified.
    automatic_consent_validation: Optional[bool] = None
    # Whether to look up lead phone numbers during intake. When disabled, lookup is required before calling or texting.
    automatic_phone_lookup: Optional[bool] = None
    # Maximum new leads accepted per UTC day. Null means unlimited; zero pauses intake.
    daily_lead_limit: Optional[int] = None
    # Tag IDs automatically assigned to leads created by this source.
    default_tag_ids: Optional[list[str]] = None
    # Tag names automatically assigned to leads created by this source.
    default_tag_names: Optional[list[str]] = None
    # Human-readable description that explains this lead source request to API users.
    description: Optional[str] = None
    # US contact-address states rejected during source intake.
    excluded_states: Optional[list[str]] = None
    # Human-readable source name.
    name: Optional[str] = None
    # Whether to normalize capitalization in incoming lead names and cities.
    normalize_incoming_data: Optional[bool] = None
    # Indicates whether leads from this source must include a TrustedForm or Leadping Consent certificate for consent proof.
    requires_trusted_form: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SourceRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SourceRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SourceRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "automaticConsentValidation": lambda n : setattr(self, 'automatic_consent_validation', n.get_bool_value()),
            "automaticPhoneLookup": lambda n : setattr(self, 'automatic_phone_lookup', n.get_bool_value()),
            "dailyLeadLimit": lambda n : setattr(self, 'daily_lead_limit', n.get_int_value()),
            "defaultTagIds": lambda n : setattr(self, 'default_tag_ids', n.get_collection_of_primitive_values(str)),
            "defaultTagNames": lambda n : setattr(self, 'default_tag_names', n.get_collection_of_primitive_values(str)),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "excludedStates": lambda n : setattr(self, 'excluded_states', n.get_collection_of_primitive_values(str)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "normalizeIncomingData": lambda n : setattr(self, 'normalize_incoming_data', n.get_bool_value()),
            "requiresTrustedForm": lambda n : setattr(self, 'requires_trusted_form', n.get_bool_value()),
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
        writer.write_bool_value("automaticConsentValidation", self.automatic_consent_validation)
        writer.write_bool_value("automaticPhoneLookup", self.automatic_phone_lookup)
        writer.write_int_value("dailyLeadLimit", self.daily_lead_limit)
        writer.write_collection_of_primitive_values("defaultTagIds", self.default_tag_ids)
        writer.write_collection_of_primitive_values("defaultTagNames", self.default_tag_names)
        writer.write_str_value("description", self.description)
        writer.write_collection_of_primitive_values("excludedStates", self.excluded_states)
        writer.write_str_value("name", self.name)
        writer.write_bool_value("normalizeIncomingData", self.normalize_incoming_data)
        writer.write_bool_value("requiresTrustedForm", self.requires_trusted_form)
        writer.write_additional_data_value(self.additional_data)
    

