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
    from .....models.create_note_request import CreateNoteRequest
    from .....models.event_table_row import EventTableRow
    from .....models.problem_details import ProblemDetails
    from .item.with_event_item_request_builder import WithEventItemRequestBuilder

class NotesRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /events/conversations/{conversationId}/notes
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new NotesRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/events/conversations/{conversationId}/notes", path_parameters)
    
    def by_event_id(self,event_id: str) -> WithEventItemRequestBuilder:
        """
        Gets an item from the leadping.events.conversations.item.notes.item collection
        param event_id: The note event identifier.
        Returns: WithEventItemRequestBuilder
        """
        if event_id is None:
            raise TypeError("event_id cannot be null.")
        from .item.with_event_item_request_builder import WithEventItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["eventId"] = event_id
        return WithEventItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def post(self,body: CreateNoteRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[EventTableRow]:
        """
        Add a note to a conversation to record details about the lead, share context with another team member or document the next follow-up.
        param body: Text to record when adding a note to a conversation.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[EventTableRow]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from .....models.problem_details import ProblemDetails

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": ProblemDetails,
            "401": ProblemDetails,
            "403": ProblemDetails,
            "404": ProblemDetails,
            "415": ProblemDetails,
            "429": ProblemDetails,
            "500": ProblemDetails,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .....models.event_table_row import EventTableRow

        return await self.request_adapter.send_async(request_info, EventTableRow, error_mapping)
    
    def to_post_request_information(self,body: CreateNoteRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Add a note to a conversation to record details about the lead, share context with another team member or document the next follow-up.
        param body: Text to record when adding a note to a conversation.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.POST, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> NotesRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: NotesRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return NotesRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class NotesRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

