from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .automation_table_row_organization import AutomationTableRow_organization
    from .automation_table_row_user import AutomationTableRow_user

@dataclass
class AutomationTableRow(AdditionalDataHolder, Parsable):
    """
    Summarizes automation data in paginated and searchable results.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Human-readable summary of the automation action outcome.
    action_summary: Optional[str] = None
    # Whether the caller can manage this automation's enrollments.
    can_manage_enrollments: Optional[bool] = None
    # Whether the current user can start this automation for a selected inbox lead.
    can_run_for_lead: Optional[bool] = None
    # Human-readable summary of the automation condition evaluation.
    condition_summary: Optional[str] = None
    # User ID of the person who created this automation table row.
    created_by_user_id: Optional[str] = None
    # Human-readable description that explains this automation table row to API users.
    description: Optional[str] = None
    # Indicates whether this automation table row is active and available in the Leadping API.
    enabled: Optional[bool] = None
    # Distinct leads with an unfinished workflow in this automation.
    enrolled_lead_count: Optional[int] = None
    # Human-readable health summary for this automation table row.
    health_summary: Optional[str] = None
    # Unique Leadping identifier for this automation table row.
    id: Optional[str] = None
    # Whether this record belongs to demo data.
    is_demo: Optional[bool] = None
    # Indicates whether Leadping manages this automation table row automatically instead of a user.
    is_system_managed: Optional[bool] = None
    # UTC timestamp when this automation last ran.
    last_run_at: Optional[datetime.datetime] = None
    # Status from the most recent automation run.
    last_run_status: Optional[str] = None
    # Management level that controls whether Leadping or the organization owns this automation setting.
    management_level: Optional[str] = None
    # UTC timestamp when this automation table row was last modified.
    modified_at: Optional[datetime.datetime] = None
    # Display name for this automation table row in the Leadping API.
    name: Optional[str] = None
    # Provides a compact API reference to another resource using its stable identifier and human-readable display name.
    organization: Optional[AutomationTableRow_organization] = None
    # Organization ID that owns this automation.
    organization_id: Optional[str] = None
    # Human-readable explanation of the automation rule being evaluated.
    rule_sentence: Optional[str] = None
    # Scope that limits where this automation table row applies in Leadping.
    scope: Optional[str] = None
    # Human-readable summary of the automation trigger that started the workflow.
    trigger_summary: Optional[str] = None
    # Automation trigger type that starts the workflow.
    trigger_type: Optional[str] = None
    # Provides a compact API reference to another resource using its stable identifier and human-readable display name.
    user: Optional[AutomationTableRow_user] = None
    # Visibility level that controls who can see this automation table row.
    visibility: Optional[str] = None
    # Enrolled leads with at least one waiting or scheduled workflow.
    waiting_lead_count: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AutomationTableRow:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AutomationTableRow
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AutomationTableRow()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .automation_table_row_organization import AutomationTableRow_organization
        from .automation_table_row_user import AutomationTableRow_user

        from .automation_table_row_organization import AutomationTableRow_organization
        from .automation_table_row_user import AutomationTableRow_user

        fields: dict[str, Callable[[Any], None]] = {
            "actionSummary": lambda n : setattr(self, 'action_summary', n.get_str_value()),
            "canManageEnrollments": lambda n : setattr(self, 'can_manage_enrollments', n.get_bool_value()),
            "canRunForLead": lambda n : setattr(self, 'can_run_for_lead', n.get_bool_value()),
            "conditionSummary": lambda n : setattr(self, 'condition_summary', n.get_str_value()),
            "createdByUserId": lambda n : setattr(self, 'created_by_user_id', n.get_str_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "enabled": lambda n : setattr(self, 'enabled', n.get_bool_value()),
            "enrolledLeadCount": lambda n : setattr(self, 'enrolled_lead_count', n.get_int_value()),
            "healthSummary": lambda n : setattr(self, 'health_summary', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "isDemo": lambda n : setattr(self, 'is_demo', n.get_bool_value()),
            "isSystemManaged": lambda n : setattr(self, 'is_system_managed', n.get_bool_value()),
            "lastRunAt": lambda n : setattr(self, 'last_run_at', n.get_datetime_value()),
            "lastRunStatus": lambda n : setattr(self, 'last_run_status', n.get_str_value()),
            "managementLevel": lambda n : setattr(self, 'management_level', n.get_str_value()),
            "modifiedAt": lambda n : setattr(self, 'modified_at', n.get_datetime_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "organization": lambda n : setattr(self, 'organization', n.get_object_value(AutomationTableRow_organization)),
            "organizationId": lambda n : setattr(self, 'organization_id', n.get_str_value()),
            "ruleSentence": lambda n : setattr(self, 'rule_sentence', n.get_str_value()),
            "scope": lambda n : setattr(self, 'scope', n.get_str_value()),
            "triggerSummary": lambda n : setattr(self, 'trigger_summary', n.get_str_value()),
            "triggerType": lambda n : setattr(self, 'trigger_type', n.get_str_value()),
            "user": lambda n : setattr(self, 'user', n.get_object_value(AutomationTableRow_user)),
            "visibility": lambda n : setattr(self, 'visibility', n.get_str_value()),
            "waitingLeadCount": lambda n : setattr(self, 'waiting_lead_count', n.get_int_value()),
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
        writer.write_str_value("actionSummary", self.action_summary)
        writer.write_bool_value("canManageEnrollments", self.can_manage_enrollments)
        writer.write_bool_value("canRunForLead", self.can_run_for_lead)
        writer.write_str_value("conditionSummary", self.condition_summary)
        writer.write_str_value("createdByUserId", self.created_by_user_id)
        writer.write_str_value("description", self.description)
        writer.write_bool_value("enabled", self.enabled)
        writer.write_int_value("enrolledLeadCount", self.enrolled_lead_count)
        writer.write_str_value("healthSummary", self.health_summary)
        writer.write_str_value("id", self.id)
        writer.write_bool_value("isDemo", self.is_demo)
        writer.write_bool_value("isSystemManaged", self.is_system_managed)
        writer.write_datetime_value("lastRunAt", self.last_run_at)
        writer.write_str_value("lastRunStatus", self.last_run_status)
        writer.write_str_value("managementLevel", self.management_level)
        writer.write_datetime_value("modifiedAt", self.modified_at)
        writer.write_str_value("name", self.name)
        writer.write_object_value("organization", self.organization)
        writer.write_str_value("organizationId", self.organization_id)
        writer.write_str_value("ruleSentence", self.rule_sentence)
        writer.write_str_value("scope", self.scope)
        writer.write_str_value("triggerSummary", self.trigger_summary)
        writer.write_str_value("triggerType", self.trigger_type)
        writer.write_object_value("user", self.user)
        writer.write_str_value("visibility", self.visibility)
        writer.write_int_value("waitingLeadCount", self.waiting_lead_count)
        writer.write_additional_data_value(self.additional_data)
    

