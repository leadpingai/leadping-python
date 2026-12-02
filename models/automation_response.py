from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .automation_action import AutomationAction
    from .automation_condition_group import AutomationConditionGroup
    from .automation_connection import AutomationConnection
    from .automation_response_organization import AutomationResponse_organization
    from .automation_response_user import AutomationResponse_user
    from .automation_trigger import AutomationTrigger

@dataclass
class AutomationResponse(AdditionalDataHolder, Parsable):
    """
    Describes automation configuration data returned by Leadping.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Automation actions configured or returned for this workflow.
    actions: Optional[list[AutomationAction]] = None
    # Grouped automation conditions used to decide whether this workflow should run.
    condition_groups: Optional[list[AutomationConditionGroup]] = None
    # Directed connections between nodes in this automation graph.
    connections: Optional[list[AutomationConnection]] = None
    # UTC timestamp when the resource was created.
    created_at: Optional[datetime.datetime] = None
    # User ID of the person who created this automation configuration response.
    created_by_user_id: Optional[str] = None
    # Human-readable description that explains this automation configuration response to API users.
    description: Optional[str] = None
    # Indicates whether this automation configuration response is active and available in the Leadping API.
    enabled: Optional[bool] = None
    # Stable unique identifier of the resource.
    id: Optional[str] = None
    # Whether this record belongs to demo data.
    is_demo: Optional[bool] = None
    # Indicates whether Leadping manages this automation configuration response automatically instead of a user.
    is_system_managed: Optional[bool] = None
    # UTC timestamp when this automation last ran.
    last_run_at: Optional[datetime.datetime] = None
    # Status from the most recent automation run.
    last_run_status: Optional[str] = None
    # Management level that controls whether Leadping or the organization owns this automation setting.
    management_level: Optional[str] = None
    # UTC timestamp when the resource was last modified, or null when it has not been updated.
    modified_at: Optional[datetime.datetime] = None
    # Human-readable display name of the resource.
    name: Optional[str] = None
    # Provides a compact API reference to another resource using its stable identifier and human-readable display name.
    organization: Optional[AutomationResponse_organization] = None
    # Organization ID that owns this automation.
    organization_id: Optional[str] = None
    # When the current automation version was saved and its schedule started.
    schedule_started_at: Optional[datetime.datetime] = None
    # Scope that limits where this automation configuration response applies in Leadping.
    scope: Optional[str] = None
    # Ends an enrolled lead’s run when an inbound SMS or MMS arrives.
    stop_on_reply: Optional[bool] = None
    # Time zone used by workflow time and day conditions in preview and runtime. Defaults to UTC.
    time_zone_id: Optional[str] = None
    # Automation triggers that can start this workflow.
    triggers: Optional[list[AutomationTrigger]] = None
    # Provides a compact API reference to another resource using its stable identifier and human-readable display name.
    user: Optional[AutomationResponse_user] = None
    # Version number for this automation configuration response schema or saved configuration.
    version: Optional[int] = None
    # Visibility level that controls who can see this automation configuration response.
    visibility: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AutomationResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AutomationResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AutomationResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .automation_action import AutomationAction
        from .automation_condition_group import AutomationConditionGroup
        from .automation_connection import AutomationConnection
        from .automation_response_organization import AutomationResponse_organization
        from .automation_response_user import AutomationResponse_user
        from .automation_trigger import AutomationTrigger

        from .automation_action import AutomationAction
        from .automation_condition_group import AutomationConditionGroup
        from .automation_connection import AutomationConnection
        from .automation_response_organization import AutomationResponse_organization
        from .automation_response_user import AutomationResponse_user
        from .automation_trigger import AutomationTrigger

        fields: dict[str, Callable[[Any], None]] = {
            "actions": lambda n : setattr(self, 'actions', n.get_collection_of_object_values(AutomationAction)),
            "conditionGroups": lambda n : setattr(self, 'condition_groups', n.get_collection_of_object_values(AutomationConditionGroup)),
            "connections": lambda n : setattr(self, 'connections', n.get_collection_of_object_values(AutomationConnection)),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "createdByUserId": lambda n : setattr(self, 'created_by_user_id', n.get_str_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "enabled": lambda n : setattr(self, 'enabled', n.get_bool_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "isDemo": lambda n : setattr(self, 'is_demo', n.get_bool_value()),
            "isSystemManaged": lambda n : setattr(self, 'is_system_managed', n.get_bool_value()),
            "lastRunAt": lambda n : setattr(self, 'last_run_at', n.get_datetime_value()),
            "lastRunStatus": lambda n : setattr(self, 'last_run_status', n.get_str_value()),
            "managementLevel": lambda n : setattr(self, 'management_level', n.get_str_value()),
            "modifiedAt": lambda n : setattr(self, 'modified_at', n.get_datetime_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "organization": lambda n : setattr(self, 'organization', n.get_object_value(AutomationResponse_organization)),
            "organizationId": lambda n : setattr(self, 'organization_id', n.get_str_value()),
            "scheduleStartedAt": lambda n : setattr(self, 'schedule_started_at', n.get_datetime_value()),
            "scope": lambda n : setattr(self, 'scope', n.get_str_value()),
            "stopOnReply": lambda n : setattr(self, 'stop_on_reply', n.get_bool_value()),
            "timeZoneId": lambda n : setattr(self, 'time_zone_id', n.get_str_value()),
            "triggers": lambda n : setattr(self, 'triggers', n.get_collection_of_object_values(AutomationTrigger)),
            "user": lambda n : setattr(self, 'user', n.get_object_value(AutomationResponse_user)),
            "version": lambda n : setattr(self, 'version', n.get_int_value()),
            "visibility": lambda n : setattr(self, 'visibility', n.get_str_value()),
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
        writer.write_collection_of_object_values("actions", self.actions)
        writer.write_collection_of_object_values("conditionGroups", self.condition_groups)
        writer.write_collection_of_object_values("connections", self.connections)
        writer.write_datetime_value("createdAt", self.created_at)
        writer.write_str_value("createdByUserId", self.created_by_user_id)
        writer.write_str_value("description", self.description)
        writer.write_bool_value("enabled", self.enabled)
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
        writer.write_datetime_value("scheduleStartedAt", self.schedule_started_at)
        writer.write_str_value("scope", self.scope)
        writer.write_bool_value("stopOnReply", self.stop_on_reply)
        writer.write_str_value("timeZoneId", self.time_zone_id)
        writer.write_collection_of_object_values("triggers", self.triggers)
        writer.write_object_value("user", self.user)
        writer.write_int_value("version", self.version)
        writer.write_str_value("visibility", self.visibility)
        writer.write_additional_data_value(self.additional_data)
    

