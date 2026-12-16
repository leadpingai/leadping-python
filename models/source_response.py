from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .source_response_created_by_user import SourceResponse_createdByUser
    from .source_response_modified_by_user import SourceResponse_modifiedByUser
    from .source_response_organization import SourceResponse_organization
    from .source_response_user import SourceResponse_user
    from .tag_summary import TagSummary

@dataclass
class SourceResponse(AdditionalDataHolder, Parsable):
    """
    Lead source configuration and identifying information for attribution.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Masked preview of the source API key for compact display.
    api_key_preview: Optional[str] = None
    # UTC timestamp when the source credential was most recently rotated.
    api_key_rotated_at: Optional[datetime.datetime] = None
    # Whether to validate consent certificates during intake. Skipped validation leaves consent unverified.
    automatic_consent_validation: Optional[bool] = None
    # Whether to look up lead phone numbers during intake. When disabled, lookup is required before calling or texting.
    automatic_phone_lookup: Optional[bool] = None
    # Indicates whether the organization or sender passed compliance review.
    compliance_approved: Optional[bool] = None
    # Configured cost charged when this source creates a billable lead.
    cost_per_lead: Optional[float] = None
    # UTC timestamp when the resource was created.
    created_at: Optional[datetime.datetime] = None
    # Provides a compact API reference to another resource using its stable identifier and human-readable display name.
    created_by_user: Optional[SourceResponse_createdByUser] = None
    # Email used to resolve the creator's avatar.
    created_by_user_email: Optional[str] = None
    # Maximum new leads accepted per UTC day. Null means unlimited; zero pauses intake.
    daily_lead_limit: Optional[int] = None
    # Tag IDs automatically assigned to leads created by this source.
    default_tag_ids: Optional[list[str]] = None
    # Default tag summaries automatically applied to leads from this source.
    default_tags: Optional[list[TagSummary]] = None
    # Human-readable description that explains this lead source response to API users.
    description: Optional[str] = None
    # Indicates whether this lead source response is active and available in the Leadping API.
    enabled: Optional[bool] = None
    # US contact-address states rejected during source intake.
    excluded_states: Optional[list[str]] = None
    # UTC timestamp when this source first delivered a lead to Leadping.
    first_lead_received_at: Optional[datetime.datetime] = None
    # Stable unique identifier of the resource.
    id: Optional[str] = None
    # Whether this record belongs to demo data.
    is_demo: Optional[bool] = None
    # UTC timestamp when this source most recently delivered a lead to Leadping.
    last_lead_received_at: Optional[datetime.datetime] = None
    # Destination market for new submissions when attached.
    market_id: Optional[str] = None
    # UTC timestamp when the resource was last modified, or null when it has not been updated.
    modified_at: Optional[datetime.datetime] = None
    # Provides a compact API reference to another resource using its stable identifier and human-readable display name.
    modified_by_user: Optional[SourceResponse_modifiedByUser] = None
    # Human-readable display name of the resource.
    name: Optional[str] = None
    # Whether to normalize capitalization in incoming lead names and cities.
    normalize_incoming_data: Optional[bool] = None
    # Provides a compact API reference to another resource using its stable identifier and human-readable display name.
    organization: Optional[SourceResponse_organization] = None
    # Read-only intake exclusions inherited from the organization that owns this source.
    organization_excluded_states: Optional[list[str]] = None
    # Indicates whether leads from this source must include a TrustedForm or Leadping Consent certificate for consent proof.
    requires_trusted_form: Optional[bool] = None
    # Provides a compact API reference to another resource using its stable identifier and human-readable display name.
    user: Optional[SourceResponse_user] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SourceResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SourceResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SourceResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .source_response_created_by_user import SourceResponse_createdByUser
        from .source_response_modified_by_user import SourceResponse_modifiedByUser
        from .source_response_organization import SourceResponse_organization
        from .source_response_user import SourceResponse_user
        from .tag_summary import TagSummary

        from .source_response_created_by_user import SourceResponse_createdByUser
        from .source_response_modified_by_user import SourceResponse_modifiedByUser
        from .source_response_organization import SourceResponse_organization
        from .source_response_user import SourceResponse_user
        from .tag_summary import TagSummary

        fields: dict[str, Callable[[Any], None]] = {
            "apiKeyPreview": lambda n : setattr(self, 'api_key_preview', n.get_str_value()),
            "apiKeyRotatedAt": lambda n : setattr(self, 'api_key_rotated_at', n.get_datetime_value()),
            "automaticConsentValidation": lambda n : setattr(self, 'automatic_consent_validation', n.get_bool_value()),
            "automaticPhoneLookup": lambda n : setattr(self, 'automatic_phone_lookup', n.get_bool_value()),
            "complianceApproved": lambda n : setattr(self, 'compliance_approved', n.get_bool_value()),
            "costPerLead": lambda n : setattr(self, 'cost_per_lead', n.get_float_value()),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "createdByUser": lambda n : setattr(self, 'created_by_user', n.get_object_value(SourceResponse_createdByUser)),
            "createdByUserEmail": lambda n : setattr(self, 'created_by_user_email', n.get_str_value()),
            "dailyLeadLimit": lambda n : setattr(self, 'daily_lead_limit', n.get_int_value()),
            "defaultTagIds": lambda n : setattr(self, 'default_tag_ids', n.get_collection_of_primitive_values(str)),
            "defaultTags": lambda n : setattr(self, 'default_tags', n.get_collection_of_object_values(TagSummary)),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "enabled": lambda n : setattr(self, 'enabled', n.get_bool_value()),
            "excludedStates": lambda n : setattr(self, 'excluded_states', n.get_collection_of_primitive_values(str)),
            "firstLeadReceivedAt": lambda n : setattr(self, 'first_lead_received_at', n.get_datetime_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "isDemo": lambda n : setattr(self, 'is_demo', n.get_bool_value()),
            "lastLeadReceivedAt": lambda n : setattr(self, 'last_lead_received_at', n.get_datetime_value()),
            "marketId": lambda n : setattr(self, 'market_id', n.get_str_value()),
            "modifiedAt": lambda n : setattr(self, 'modified_at', n.get_datetime_value()),
            "modifiedByUser": lambda n : setattr(self, 'modified_by_user', n.get_object_value(SourceResponse_modifiedByUser)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "normalizeIncomingData": lambda n : setattr(self, 'normalize_incoming_data', n.get_bool_value()),
            "organization": lambda n : setattr(self, 'organization', n.get_object_value(SourceResponse_organization)),
            "organizationExcludedStates": lambda n : setattr(self, 'organization_excluded_states', n.get_collection_of_primitive_values(str)),
            "requiresTrustedForm": lambda n : setattr(self, 'requires_trusted_form', n.get_bool_value()),
            "user": lambda n : setattr(self, 'user', n.get_object_value(SourceResponse_user)),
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
        writer.write_str_value("apiKeyPreview", self.api_key_preview)
        writer.write_datetime_value("apiKeyRotatedAt", self.api_key_rotated_at)
        writer.write_bool_value("automaticConsentValidation", self.automatic_consent_validation)
        writer.write_bool_value("automaticPhoneLookup", self.automatic_phone_lookup)
        writer.write_bool_value("complianceApproved", self.compliance_approved)
        writer.write_float_value("costPerLead", self.cost_per_lead)
        writer.write_datetime_value("createdAt", self.created_at)
        writer.write_object_value("createdByUser", self.created_by_user)
        writer.write_str_value("createdByUserEmail", self.created_by_user_email)
        writer.write_int_value("dailyLeadLimit", self.daily_lead_limit)
        writer.write_collection_of_primitive_values("defaultTagIds", self.default_tag_ids)
        writer.write_collection_of_object_values("defaultTags", self.default_tags)
        writer.write_str_value("description", self.description)
        writer.write_bool_value("enabled", self.enabled)
        writer.write_collection_of_primitive_values("excludedStates", self.excluded_states)
        writer.write_datetime_value("firstLeadReceivedAt", self.first_lead_received_at)
        writer.write_str_value("id", self.id)
        writer.write_bool_value("isDemo", self.is_demo)
        writer.write_datetime_value("lastLeadReceivedAt", self.last_lead_received_at)
        writer.write_str_value("marketId", self.market_id)
        writer.write_datetime_value("modifiedAt", self.modified_at)
        writer.write_object_value("modifiedByUser", self.modified_by_user)
        writer.write_str_value("name", self.name)
        writer.write_bool_value("normalizeIncomingData", self.normalize_incoming_data)
        writer.write_object_value("organization", self.organization)
        writer.write_collection_of_primitive_values("organizationExcludedStates", self.organization_excluded_states)
        writer.write_bool_value("requiresTrustedForm", self.requires_trusted_form)
        writer.write_object_value("user", self.user)
        writer.write_additional_data_value(self.additional_data)
    

