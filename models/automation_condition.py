from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .automation_condition_settings import AutomationCondition_settings

@dataclass
class AutomationCondition(AdditionalDataHolder, Parsable):
    """
    Public Leadping API schema for automation condition data.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Unique Leadping identifier for this automation condition.
    id: Optional[str] = None
    # Indicates whether this automation condition is active and allowed to run.
    is_enabled: Optional[bool] = None
    # Automation comparison operator used by this condition.
    operator: Optional[str] = None
    # The priority property
    priority: Optional[int] = None
    # Key-value settings that configure how this automation condition behaves.
    settings: Optional[AutomationCondition_settings] = None
    # Type classification used to route and interpret this automation condition in the Leadping API.
    type: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AutomationCondition:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AutomationCondition
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AutomationCondition()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .automation_condition_settings import AutomationCondition_settings

        from .automation_condition_settings import AutomationCondition_settings

        fields: dict[str, Callable[[Any], None]] = {
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "isEnabled": lambda n : setattr(self, 'is_enabled', n.get_bool_value()),
            "operator": lambda n : setattr(self, 'operator', n.get_str_value()),
            "priority": lambda n : setattr(self, 'priority', n.get_int_value()),
            "settings": lambda n : setattr(self, 'settings', n.get_object_value(AutomationCondition_settings)),
            "type": lambda n : setattr(self, 'type', n.get_str_value()),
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
        writer.write_str_value("id", self.id)
        writer.write_bool_value("isEnabled", self.is_enabled)
        writer.write_str_value("operator", self.operator)
        writer.write_int_value("priority", self.priority)
        writer.write_object_value("settings", self.settings)
        writer.write_str_value("type", self.type)
        writer.write_additional_data_value(self.additional_data)
    

