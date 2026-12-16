from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .analytics_date_range import AnalyticsDateRange
    from .automation_metrics_row import AutomationMetricsRow
    from .communication_performance import CommunicationPerformance
    from .customer_activation_health import CustomerActivationHealth
    from .customer_analytics_summary import CustomerAnalyticsSummary
    from .customer_automation_health import CustomerAutomationHealth
    from .customer_communication_usage import CustomerCommunicationUsage
    from .customer_lead_outcomes import CustomerLeadOutcomes
    from .customer_lead_source_breakdown import CustomerLeadSourceBreakdown
    from .customer_lead_trend import CustomerLeadTrend
    from .customer_needs_attention_item import CustomerNeedsAttentionItem
    from .customer_response_metrics import CustomerResponseMetrics
    from .source_metrics_row import SourceMetricsRow
    from .user_metrics_row import UserMetricsRow

@dataclass
class CustomerAnalyticsResponse(AdditionalDataHolder, Parsable):
    """
    Aggregates an organization's lead performance, response speed, communication usage, automation health, and activation insights.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Summarizes an organization's progress and blockers across onboarding, billing, telephony, compliance, and launch readiness.
    activation_health: Optional[CustomerActivationHealth] = None
    # Summarizes automation coverage, execution success, failures, and workflows requiring organization attention.
    automation_health: Optional[CustomerAutomationHealth] = None
    # Lead cohorts grouped by automation run during each intake period.
    automation_metrics: Optional[list[AutomationMetricsRow]] = None
    # Aggregates an organization's SMS, MMS, and calling activity, delivery outcomes, and billable usage over time.
    communication_usage: Optional[CustomerCommunicationUsage] = None
    # Date and time when this Leadping customer analytics was generated.
    generated_at: Optional[datetime.datetime] = None
    # Whether the report includes demo data, subject to the current display preference.
    includes_demo_data: Optional[bool] = None
    # Current outcomes for non-deleted, non-demo leads created in the selected period.
    lead_outcomes: Optional[CustomerLeadOutcomes] = None
    # Collection of lead sources included with this Leadping customer analytics.
    lead_sources: Optional[list[CustomerLeadSourceBreakdown]] = None
    # Measures lead creation, qualification, and conversion activity within one reporting time bucket.
    lead_trend: Optional[CustomerLeadTrend] = None
    # Date and time when this Leadping customer analytics was needs attention.
    needs_attention: Optional[list[CustomerNeedsAttentionItem]] = None
    # Period totals and daily or weekly communication trends.
    performance: Optional[CommunicationPerformance] = None
    # Current outcomes for non-deleted, non-demo leads created in the selected period.
    previous_outcomes: Optional[CustomerLeadOutcomes] = None
    # Defines the inclusive reporting window and comparison window used to calculate Leadping analytics.
    range: Optional[AnalyticsDateRange] = None
    # Measures how quickly and consistently an organization responds to leads across supported communication channels.
    response_metrics: Optional[CustomerResponseMetrics] = None
    # Lead intake and conversions for each configured source.
    source_metrics: Optional[list[SourceMetricsRow]] = None
    # Name of the source when the report covers a single source.
    source_name: Optional[str] = None
    # Summarizes an organization's primary lead, response, communication, and conversion KPIs for the selected period.
    summary: Optional[CustomerAnalyticsSummary] = None
    # Selected-period lead outcomes by current assignee for each organization user.
    user_metrics: Optional[list[UserMetricsRow]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CustomerAnalyticsResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CustomerAnalyticsResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CustomerAnalyticsResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .analytics_date_range import AnalyticsDateRange
        from .automation_metrics_row import AutomationMetricsRow
        from .communication_performance import CommunicationPerformance
        from .customer_activation_health import CustomerActivationHealth
        from .customer_analytics_summary import CustomerAnalyticsSummary
        from .customer_automation_health import CustomerAutomationHealth
        from .customer_communication_usage import CustomerCommunicationUsage
        from .customer_lead_outcomes import CustomerLeadOutcomes
        from .customer_lead_source_breakdown import CustomerLeadSourceBreakdown
        from .customer_lead_trend import CustomerLeadTrend
        from .customer_needs_attention_item import CustomerNeedsAttentionItem
        from .customer_response_metrics import CustomerResponseMetrics
        from .source_metrics_row import SourceMetricsRow
        from .user_metrics_row import UserMetricsRow

        from .analytics_date_range import AnalyticsDateRange
        from .automation_metrics_row import AutomationMetricsRow
        from .communication_performance import CommunicationPerformance
        from .customer_activation_health import CustomerActivationHealth
        from .customer_analytics_summary import CustomerAnalyticsSummary
        from .customer_automation_health import CustomerAutomationHealth
        from .customer_communication_usage import CustomerCommunicationUsage
        from .customer_lead_outcomes import CustomerLeadOutcomes
        from .customer_lead_source_breakdown import CustomerLeadSourceBreakdown
        from .customer_lead_trend import CustomerLeadTrend
        from .customer_needs_attention_item import CustomerNeedsAttentionItem
        from .customer_response_metrics import CustomerResponseMetrics
        from .source_metrics_row import SourceMetricsRow
        from .user_metrics_row import UserMetricsRow

        fields: dict[str, Callable[[Any], None]] = {
            "activationHealth": lambda n : setattr(self, 'activation_health', n.get_object_value(CustomerActivationHealth)),
            "automationHealth": lambda n : setattr(self, 'automation_health', n.get_object_value(CustomerAutomationHealth)),
            "automationMetrics": lambda n : setattr(self, 'automation_metrics', n.get_collection_of_object_values(AutomationMetricsRow)),
            "communicationUsage": lambda n : setattr(self, 'communication_usage', n.get_object_value(CustomerCommunicationUsage)),
            "generatedAt": lambda n : setattr(self, 'generated_at', n.get_datetime_value()),
            "includesDemoData": lambda n : setattr(self, 'includes_demo_data', n.get_bool_value()),
            "leadOutcomes": lambda n : setattr(self, 'lead_outcomes', n.get_object_value(CustomerLeadOutcomes)),
            "leadSources": lambda n : setattr(self, 'lead_sources', n.get_collection_of_object_values(CustomerLeadSourceBreakdown)),
            "leadTrend": lambda n : setattr(self, 'lead_trend', n.get_object_value(CustomerLeadTrend)),
            "needsAttention": lambda n : setattr(self, 'needs_attention', n.get_collection_of_object_values(CustomerNeedsAttentionItem)),
            "performance": lambda n : setattr(self, 'performance', n.get_object_value(CommunicationPerformance)),
            "previousOutcomes": lambda n : setattr(self, 'previous_outcomes', n.get_object_value(CustomerLeadOutcomes)),
            "range": lambda n : setattr(self, 'range', n.get_object_value(AnalyticsDateRange)),
            "responseMetrics": lambda n : setattr(self, 'response_metrics', n.get_object_value(CustomerResponseMetrics)),
            "sourceMetrics": lambda n : setattr(self, 'source_metrics', n.get_collection_of_object_values(SourceMetricsRow)),
            "sourceName": lambda n : setattr(self, 'source_name', n.get_str_value()),
            "summary": lambda n : setattr(self, 'summary', n.get_object_value(CustomerAnalyticsSummary)),
            "userMetrics": lambda n : setattr(self, 'user_metrics', n.get_collection_of_object_values(UserMetricsRow)),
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
        writer.write_object_value("activationHealth", self.activation_health)
        writer.write_object_value("automationHealth", self.automation_health)
        writer.write_collection_of_object_values("automationMetrics", self.automation_metrics)
        writer.write_object_value("communicationUsage", self.communication_usage)
        writer.write_datetime_value("generatedAt", self.generated_at)
        writer.write_bool_value("includesDemoData", self.includes_demo_data)
        writer.write_object_value("leadOutcomes", self.lead_outcomes)
        writer.write_collection_of_object_values("leadSources", self.lead_sources)
        writer.write_object_value("leadTrend", self.lead_trend)
        writer.write_collection_of_object_values("needsAttention", self.needs_attention)
        writer.write_object_value("performance", self.performance)
        writer.write_object_value("previousOutcomes", self.previous_outcomes)
        writer.write_object_value("range", self.range)
        writer.write_object_value("responseMetrics", self.response_metrics)
        writer.write_collection_of_object_values("sourceMetrics", self.source_metrics)
        writer.write_str_value("sourceName", self.source_name)
        writer.write_object_value("summary", self.summary)
        writer.write_collection_of_object_values("userMetrics", self.user_metrics)
        writer.write_additional_data_value(self.additional_data)
    

