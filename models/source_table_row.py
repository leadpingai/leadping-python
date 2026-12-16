from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .source_table_row_created_by_user import SourceTableRow_createdByUser
    from .source_table_row_modified_by_user import SourceTableRow_modifiedByUser
    from .source_table_row_organization import SourceTableRow_organization
    from .source_table_row_user import SourceTableRow_user
    from .tag_summary import TagSummary

@dataclass
class SourceTableRow(AdditionalDataHolder, Parsable):
    """
    Summarizes lead source data in paginated and searchable results.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # UTC timestamp when the source API key was last used.
    api_key_last_used_at: Optional[datetime.datetime] = None
    # Masked preview of the source API key for compact display.
    api_key_preview: Optional[str] = None
    # UTC timestamp when the source credential was most recently rotated.
    api_key_rotated_at: Optional[datetime.datetime] = None
    # Total number of authenticated requests made with this source API key.
    api_key_total_uses: Optional[int] = None
    # Whether to validate consent certificates during intake. Skipped validation leaves consent unverified.
    automatic_consent_validation: Optional[bool] = None
    # Whether lead phone numbers are looked up automatically during intake.
    automatic_phone_lookup: Optional[bool] = None
    # Whether this source is eligible for lead file imports.
    can_import_leads: Optional[bool] = None
    # Indicates whether the organization or sender passed compliance review.
    compliance_approved: Optional[bool] = None
    # Configured cost charged when this source creates a billable lead.
    cost_per_lead: Optional[float] = None
    # UTC timestamp when this lead source table row was created.
    created_at: Optional[datetime.datetime] = None
    # Provides a compact API reference to another resource using its stable identifier and human-readable display name.
    created_by_user: Optional[SourceTableRow_createdByUser] = None
    # Tag IDs automatically assigned to leads created by this source.
    default_tag_ids: Optional[list[str]] = None
    # Default tag summaries automatically applied to leads from this source.
    default_tags: Optional[list[TagSummary]] = None
    # Human-readable description that explains this lead source table row to API users.
    description: Optional[str] = None
    # Indicates whether this lead source table row is active and available in the Leadping API.
    enabled: Optional[bool] = None
    # UTC timestamp when this source first delivered a lead to Leadping.
    first_lead_received_at: Optional[datetime.datetime] = None
    # Unique Leadping identifier for this lead source table row.
    id: Optional[str] = None
    # Whether this record belongs to demo data.
    is_demo: Optional[bool] = None
    # Whether this is the organization's default file upload source.
    is_file_upload_source: Optional[bool] = None
    # UTC timestamp when this source most recently delivered a lead to Leadping.
    last_lead_received_at: Optional[datetime.datetime] = None
    # UTC timestamp when this lead source table row was last modified.
    modified_at: Optional[datetime.datetime] = None
    # Provides a compact API reference to another resource using its stable identifier and human-readable display name.
    modified_by_user: Optional[SourceTableRow_modifiedByUser] = None
    # Display name for this lead source table row in the Leadping API.
    name: Optional[str] = None
    # Whether to normalize capitalization in incoming lead names and cities.
    normalize_incoming_data: Optional[bool] = None
    # Provides a compact API reference to another resource using its stable identifier and human-readable display name.
    organization: Optional[SourceTableRow_organization] = None
    # Organization ID that owns this lead source.
    organization_id: Optional[str] = None
    # Indicates whether leads from this source must include a TrustedForm or Leadping Consent certificate for consent proof.
    requires_trusted_form: Optional[bool] = None
    # Provides a compact API reference to another resource using its stable identifier and human-readable display name.
    user: Optional[SourceTableRow_user] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SourceTableRow:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SourceTableRow
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SourceTableRow()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .source_table_row_created_by_user import SourceTableRow_createdByUser
        from .source_table_row_modified_by_user import SourceTableRow_modifiedByUser
        from .source_table_row_organization import SourceTableRow_organization
        from .source_table_row_user import SourceTableRow_user
        from .tag_summary import TagSummary

        from .source_table_row_created_by_user import SourceTableRow_createdByUser
        from .source_table_row_modified_by_user import SourceTableRow_modifiedByUser
        from .source_table_row_organization import SourceTableRow_organization
        from .source_table_row_user import SourceTableRow_user
        from .tag_summary import TagSummary

        fields: dict[str, Callable[[Any], None]] = {
            "apiKeyLastUsedAt": lambda n : setattr(self, 'api_key_last_used_at', n.get_datetime_value()),
            "apiKeyPreview": lambda n : setattr(self, 'api_key_preview', n.get_str_value()),
            "apiKeyRotatedAt": lambda n : setattr(self, 'api_key_rotated_at', n.get_datetime_value()),
            "apiKeyTotalUses": lambda n : setattr(self, 'api_key_total_uses', n.get_int_value()),
            "automaticConsentValidation": lambda n : setattr(self, 'automatic_consent_validation', n.get_bool_value()),
            "automaticPhoneLookup": lambda n : setattr(self, 'automatic_phone_lookup', n.get_bool_value()),
            "canImportLeads": lambda n : setattr(self, 'can_import_leads', n.get_bool_value()),
            "complianceApproved": lambda n : setattr(self, 'compliance_approved', n.get_bool_value()),
            "costPerLead": lambda n : setattr(self, 'cost_per_lead', n.get_float_value()),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "createdByUser": lambda n : setattr(self, 'created_by_user', n.get_object_value(SourceTableRow_createdByUser)),
            "defaultTagIds": lambda n : setattr(self, 'default_tag_ids', n.get_collection_of_primitive_values(str)),
            "defaultTags": lambda n : setattr(self, 'default_tags', n.get_collection_of_object_values(TagSummary)),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "enabled": lambda n : setattr(self, 'enabled', n.get_bool_value()),
            "firstLeadReceivedAt": lambda n : setattr(self, 'first_lead_received_at', n.get_datetime_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "isDemo": lambda n : setattr(self, 'is_demo', n.get_bool_value()),
            "isFileUploadSource": lambda n : setattr(self, 'is_file_upload_source', n.get_bool_value()),
            "lastLeadReceivedAt": lambda n : setattr(self, 'last_lead_received_at', n.get_datetime_value()),
            "modifiedAt": lambda n : setattr(self, 'modified_at', n.get_datetime_value()),
            "modifiedByUser": lambda n : setattr(self, 'modified_by_user', n.get_object_value(SourceTableRow_modifiedByUser)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "normalizeIncomingData": lambda n : setattr(self, 'normalize_incoming_data', n.get_bool_value()),
            "organization": lambda n : setattr(self, 'organization', n.get_object_value(SourceTableRow_organization)),
            "organizationId": lambda n : setattr(self, 'organization_id', n.get_str_value()),
            "requiresTrustedForm": lambda n : setattr(self, 'requires_trusted_form', n.get_bool_value()),
            "user": lambda n : setattr(self, 'user', n.get_object_value(SourceTableRow_user)),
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
        writer.write_datetime_value("apiKeyLastUsedAt", self.api_key_last_used_at)
        writer.write_str_value("apiKeyPreview", self.api_key_preview)
        writer.write_datetime_value("apiKeyRotatedAt", self.api_key_rotated_at)
        writer.write_int_value("apiKeyTotalUses", self.api_key_total_uses)
        writer.write_bool_value("automaticConsentValidation", self.automatic_consent_validation)
        writer.write_bool_value("automaticPhoneLookup", self.automatic_phone_lookup)
        writer.write_bool_value("canImportLeads", self.can_import_leads)
        writer.write_bool_value("complianceApproved", self.compliance_approved)
        writer.write_float_value("costPerLead", self.cost_per_lead)
        writer.write_datetime_value("createdAt", self.created_at)
        writer.write_object_value("createdByUser", self.created_by_user)
        writer.write_collection_of_primitive_values("defaultTagIds", self.default_tag_ids)
        writer.write_collection_of_object_values("defaultTags", self.default_tags)
        writer.write_str_value("description", self.description)
        writer.write_bool_value("enabled", self.enabled)
        writer.write_datetime_value("firstLeadReceivedAt", self.first_lead_received_at)
        writer.write_str_value("id", self.id)
        writer.write_bool_value("isDemo", self.is_demo)
        writer.write_bool_value("isFileUploadSource", self.is_file_upload_source)
        writer.write_datetime_value("lastLeadReceivedAt", self.last_lead_received_at)
        writer.write_datetime_value("modifiedAt", self.modified_at)
        writer.write_object_value("modifiedByUser", self.modified_by_user)
        writer.write_str_value("name", self.name)
        writer.write_bool_value("normalizeIncomingData", self.normalize_incoming_data)
        writer.write_object_value("organization", self.organization)
        writer.write_str_value("organizationId", self.organization_id)
        writer.write_bool_value("requiresTrustedForm", self.requires_trusted_form)
        writer.write_object_value("user", self.user)
        writer.write_additional_data_value(self.additional_data)
    

