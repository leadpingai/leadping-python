from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import Parsable, ParsableFactory
from typing import Any, Optional, TYPE_CHECKING, Union
from warnings import warn

if TYPE_CHECKING:
    from ....models.outgoing_number_selection_response import OutgoingNumberSelectionResponse
    from ....models.problem_details import ProblemDetails

class OutboundReadinessRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /conversations/{conversation-id}/outbound-readiness
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new OutboundReadinessRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/conversations/{conversation%2Did}/outbound-readiness{?voice*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[OutboundReadinessRequestBuilderGetQueryParameters]] = None) -> Optional[OutgoingNumberSelectionResponse]:
        """
        Check whether the outbound sender is ready for SMS and calls in a conversation you can access, without sending a message or placing a call.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[OutgoingNumberSelectionResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ....models.problem_details import ProblemDetails

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": ProblemDetails,
            "401": ProblemDetails,
            "403": ProblemDetails,
            "404": ProblemDetails,
            "429": ProblemDetails,
            "500": ProblemDetails,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ....models.outgoing_number_selection_response import OutgoingNumberSelectionResponse

        return await self.request_adapter.send_async(request_info, OutgoingNumberSelectionResponse, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[OutboundReadinessRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Check whether the outbound sender is ready for SMS and calls in a conversation you can access, without sending a message or placing a call.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> OutboundReadinessRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: OutboundReadinessRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return OutboundReadinessRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class OutboundReadinessRequestBuilderGetQueryParameters():
        """
        Check whether the outbound sender is ready for SMS and calls in a conversation you can access, without sending a message or placing a call.
        """
        # Whether to check call readiness. When false, checks SMS readiness.
        voice: Optional[bool] = None

    
    @dataclass
    class OutboundReadinessRequestBuilderGetRequestConfiguration(RequestConfiguration[OutboundReadinessRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

