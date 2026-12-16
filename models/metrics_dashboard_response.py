from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .automation_metrics_row import AutomationMetricsRow
    from .customer_automation_health import CustomerAutomationHealth
    from .customer_communication_usage import CustomerCommunicationUsage
    from .customer_lead_outcomes import CustomerLeadOutcomes
    from .customer_lead_trend import CustomerLeadTrend

@dataclass
class MetricsDashboardResponse(AdditionalDataHolder, Parsable):
    """
    Lead outcomes and channel activity for the selected organization or source.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Summarizes automation coverage, execution success, failures, and workflows requiring organization attention.
    automation_health: Optional[CustomerAutomationHealth] = None
    # Lead cohorts grouped by automation run during each intake period.
    automation_metrics: Optional[list[AutomationMetricsRow]] = None
    # Aggregates an organization's SMS, MMS, and calling activity, delivery outcomes, and billable usage over time.
    communication_usage: Optional[CustomerCommunicationUsage] = None
    # Whether the report includes demo data, subject to the current display preference.
    includes_demo_data: Optional[bool] = None
    # Current outcomes for non-deleted, non-demo leads created in the selected period.
    lead_outcomes: Optional[CustomerLeadOutcomes] = None
    # Measures lead creation, qualification, and conversion activity within one reporting time bucket.
    lead_trend: Optional[CustomerLeadTrend] = None
    # Current outcomes for non-deleted, non-demo leads created in the selected period.
    previous_outcomes: Optional[CustomerLeadOutcomes] = None
    # Name of the source when the report covers a single source.
    source_name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> MetricsDashboardResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: MetricsDashboardResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return MetricsDashboardResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .automation_metrics_row import AutomationMetricsRow
        from .customer_automation_health import CustomerAutomationHealth
        from .customer_communication_usage import CustomerCommunicationUsage
        from .customer_lead_outcomes import CustomerLeadOutcomes
        from .customer_lead_trend import CustomerLeadTrend

        from .automation_metrics_row import AutomationMetricsRow
        from .customer_automation_health import CustomerAutomationHealth
        from .customer_communication_usage import CustomerCommunicationUsage
        from .customer_lead_outcomes import CustomerLeadOutcomes
        from .customer_lead_trend import CustomerLeadTrend

        fields: dict[str, Callable[[Any], None]] = {
            "automationHealth": lambda n : setattr(self, 'automation_health', n.get_object_value(CustomerAutomationHealth)),
            "automationMetrics": lambda n : setattr(self, 'automation_metrics', n.get_collection_of_object_values(AutomationMetricsRow)),
            "communicationUsage": lambda n : setattr(self, 'communication_usage', n.get_object_value(CustomerCommunicationUsage)),
            "includesDemoData": lambda n : setattr(self, 'includes_demo_data', n.get_bool_value()),
            "leadOutcomes": lambda n : setattr(self, 'lead_outcomes', n.get_object_value(CustomerLeadOutcomes)),
            "leadTrend": lambda n : setattr(self, 'lead_trend', n.get_object_value(CustomerLeadTrend)),
            "previousOutcomes": lambda n : setattr(self, 'previous_outcomes', n.get_object_value(CustomerLeadOutcomes)),
            "sourceName": lambda n : setattr(self, 'source_name', n.get_str_value()),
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
        writer.write_object_value("automationHealth", self.automation_health)
        writer.write_collection_of_object_values("automationMetrics", self.automation_metrics)
        writer.write_object_value("communicationUsage", self.communication_usage)
        writer.write_bool_value("includesDemoData", self.includes_demo_data)
        writer.write_object_value("leadOutcomes", self.lead_outcomes)
        writer.write_object_value("leadTrend", self.lead_trend)
        writer.write_object_value("previousOutcomes", self.previous_outcomes)
        writer.write_str_value("sourceName", self.source_name)
        writer.write_additional_data_value(self.additional_data)
    

