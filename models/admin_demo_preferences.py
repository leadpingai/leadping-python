from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class AdminDemoPreferences(AdditionalDataHolder, Parsable):
    """
    Controls display preferences for an individual platform admin.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Whether demo records are included in the administrator's views.
    show_demo_data: Optional[bool] = None
    # Whether demo records display a demo indicator.
    show_demo_markers: Optional[bool] = None
    # Whether platform admin controls appear when viewing an organization.
    show_organization_admin_controls: Optional[bool] = None
    # Whether financial metrics appear on the platform overview.
    show_overview_financials: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AdminDemoPreferences:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AdminDemoPreferences
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AdminDemoPreferences()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "showDemoData": lambda n : setattr(self, 'show_demo_data', n.get_bool_value()),
            "showDemoMarkers": lambda n : setattr(self, 'show_demo_markers', n.get_bool_value()),
            "showOrganizationAdminControls": lambda n : setattr(self, 'show_organization_admin_controls', n.get_bool_value()),
            "showOverviewFinancials": lambda n : setattr(self, 'show_overview_financials', n.get_bool_value()),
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
        writer.write_bool_value("showDemoData", self.show_demo_data)
        writer.write_bool_value("showDemoMarkers", self.show_demo_markers)
        writer.write_bool_value("showOrganizationAdminControls", self.show_organization_admin_controls)
        writer.write_bool_value("showOverviewFinancials", self.show_overview_financials)
        writer.write_additional_data_value(self.additional_data)
    

