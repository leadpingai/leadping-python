from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .billing_plan import BillingPlan

@dataclass
class ChangeBillingPlanRequest(AdditionalDataHolder, Parsable):
    """
    Identifies the billing plan to apply to the organization.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Identifies the Leadping subscription plan that determines organization features, allowances, and billing behavior.
    billing_plan: Optional[BillingPlan] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ChangeBillingPlanRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ChangeBillingPlanRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ChangeBillingPlanRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .billing_plan import BillingPlan

        from .billing_plan import BillingPlan

        fields: dict[str, Callable[[Any], None]] = {
            "billingPlan": lambda n : setattr(self, 'billing_plan', n.get_enum_value(BillingPlan)),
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
        writer.write_enum_value("billingPlan", self.billing_plan)
        writer.write_additional_data_value(self.additional_data)
    

