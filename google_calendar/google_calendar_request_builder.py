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
    from ..models.calendar_settings import CalendarSettings
    from ..models.problem_details import ProblemDetails
    from .authorize.authorize_request_builder import AuthorizeRequestBuilder
    from .callback.callback_request_builder import CallbackRequestBuilder
    from .webhook.webhook_request_builder import WebhookRequestBuilder

class GoogleCalendarRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /google-calendar
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new GoogleCalendarRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/google-calendar", path_parameters)
    
    async def delete(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> None:
        """
        Removes the current user's Google Calendar connection for this organization. Return to authorization to connect again.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: None
        """
        request_info = self.to_delete_request_information(
            request_configuration
        )
        from ..models.problem_details import ProblemDetails

        error_mapping: dict[str, type[ParsableFactory]] = {
            "401": ProblemDetails,
            "403": ProblemDetails,
            "429": ProblemDetails,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        return await self.request_adapter.send_no_response_content_async(request_info, error_mapping)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[CalendarSettings]:
        """
        Returns the current user's connection status, available calendars and appointment calendar selections in this organization.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CalendarSettings]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ..models.problem_details import ProblemDetails

        error_mapping: dict[str, type[ParsableFactory]] = {
            "401": ProblemDetails,
            "403": ProblemDetails,
            "429": ProblemDetails,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.calendar_settings import CalendarSettings

        return await self.request_adapter.send_async(request_info, CalendarSettings, error_mapping)
    
    async def put(self,body: CalendarSettings, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[CalendarSettings]:
        """
        Choose the destination for callback appointments and the calendars to check for scheduling conflicts for the current user.
        param body: Google Calendar connection status, appointment destination and calendars checked for scheduling conflicts.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CalendarSettings]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_put_request_information(
            body, request_configuration
        )
        from ..models.problem_details import ProblemDetails

        error_mapping: dict[str, type[ParsableFactory]] = {
            "401": ProblemDetails,
            "403": ProblemDetails,
            "429": ProblemDetails,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.calendar_settings import CalendarSettings

        return await self.request_adapter.send_async(request_info, CalendarSettings, error_mapping)
    
    def to_delete_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Removes the current user's Google Calendar connection for this organization. Return to authorization to connect again.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.DELETE, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/problem+json")
        return request_info
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Returns the current user's connection status, available calendars and appointment calendar selections in this organization.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "text/plain;q=0.9")
        return request_info
    
    def to_put_request_information(self,body: CalendarSettings, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Choose the destination for callback appointments and the calendars to check for scheduling conflicts for the current user.
        param body: Google Calendar connection status, appointment destination and calendars checked for scheduling conflicts.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.PUT, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "text/plain;q=0.9")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> GoogleCalendarRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: GoogleCalendarRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return GoogleCalendarRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def authorize(self) -> AuthorizeRequestBuilder:
        """
        The authorize property
        """
        from .authorize.authorize_request_builder import AuthorizeRequestBuilder

        return AuthorizeRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def callback(self) -> CallbackRequestBuilder:
        """
        The callback property
        """
        from .callback.callback_request_builder import CallbackRequestBuilder

        return CallbackRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def webhook(self) -> WebhookRequestBuilder:
        """
        The webhook property
        """
        from .webhook.webhook_request_builder import WebhookRequestBuilder

        return WebhookRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class GoogleCalendarRequestBuilderDeleteRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class GoogleCalendarRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class GoogleCalendarRequestBuilderPutRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

