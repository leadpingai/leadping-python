from __future__ import annotations
import datetime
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
    from ...models.customer_analytics_response import CustomerAnalyticsResponse
    from ...models.problem_details import ProblemDetails
    from .export.export_request_builder import ExportRequestBuilder
    from .message_templates.message_templates_request_builder import MessageTemplatesRequestBuilder
    from .sources.sources_request_builder import SourcesRequestBuilder

class MyRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /analytics/my
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new MyRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/analytics/my{?days*,endAt*,startAt*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[MyRequestBuilderGetQueryParameters]] = None) -> Optional[CustomerAnalyticsResponse]:
        """
        Returns current-organization analytics for lead communication, including event volume, response metrics, and date-range filtering.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CustomerAnalyticsResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ...models.problem_details import ProblemDetails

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
        from ...models.customer_analytics_response import CustomerAnalyticsResponse

        return await self.request_adapter.send_async(request_info, CustomerAnalyticsResponse, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[MyRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Returns current-organization analytics for lead communication, including event volume, response metrics, and date-range filtering.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> MyRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: MyRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return MyRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def export(self) -> ExportRequestBuilder:
        """
        The export property
        """
        from .export.export_request_builder import ExportRequestBuilder

        return ExportRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def message_templates(self) -> MessageTemplatesRequestBuilder:
        """
        The messageTemplates property
        """
        from .message_templates.message_templates_request_builder import MessageTemplatesRequestBuilder

        return MessageTemplatesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def sources(self) -> SourcesRequestBuilder:
        """
        The sources property
        """
        from .sources.sources_request_builder import SourcesRequestBuilder

        return SourcesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class MyRequestBuilderGetQueryParameters():
        """
        Returns current-organization analytics for lead communication, including event volume, response metrics, and date-range filtering.
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "end_at":
                return "endAt"
            if original_name == "start_at":
                return "startAt"
            if original_name == "days":
                return "days"
            return original_name
        
        # Optional number of recent days to include when explicit timestamps are not supplied.
        days: Optional[int] = None

        # Optional exclusive end timestamp for the analytics period.
        end_at: Optional[datetime.datetime] = None

        # Optional inclusive start timestamp for the analytics period.
        start_at: Optional[datetime.datetime] = None

    
    @dataclass
    class MyRequestBuilderGetRequestConfiguration(RequestConfiguration[MyRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

