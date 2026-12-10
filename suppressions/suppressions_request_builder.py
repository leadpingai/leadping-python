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
    from ..models.problem_details import ProblemDetails
    from ..models.suppression_entry_request import SuppressionEntryRequest
    from ..models.suppression_upsert_response import SuppressionUpsertResponse
    from .admin.admin_request_builder import AdminRequestBuilder
    from .all.all_request_builder import AllRequestBuilder
    from .check.check_request_builder import CheckRequestBuilder
    from .item.suppressions_item_request_builder import SuppressionsItemRequestBuilder
    from .release.release_request_builder import ReleaseRequestBuilder

class SuppressionsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /suppressions
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new SuppressionsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/suppressions", path_parameters)
    
    def by_id(self,id: str) -> SuppressionsItemRequestBuilder:
        """
        Gets an item from the leadping.suppressions.item collection
        param id: The unique identifier of the suppression entry to retrieve.
        Returns: SuppressionsItemRequestBuilder
        """
        if id is None:
            raise TypeError("id cannot be null.")
        from .item.suppressions_item_request_builder import SuppressionsItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["id"] = id
        return SuppressionsItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def post(self,body: SuppressionEntryRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[SuppressionUpsertResponse]:
        """
        Creates the suppression if it does not exist. Matches within the current organization by channel, normalizedrecipient and suppression source. A matching entry keeps its ID and is updated or reactivated according tothe suppression history. The created field reports whether this request inserted the entry.
        param body: Defines a recipient and communication channel to suppress, release, or check before Leadping sends outreach.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[SuppressionUpsertResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from ..models.problem_details import ProblemDetails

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
        from ..models.suppression_upsert_response import SuppressionUpsertResponse

        return await self.request_adapter.send_async(request_info, SuppressionUpsertResponse, error_mapping)
    
    def to_post_request_information(self,body: SuppressionEntryRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Creates the suppression if it does not exist. Matches within the current organization by channel, normalizedrecipient and suppression source. A matching entry keeps its ID and is updated or reactivated according tothe suppression history. The created field reports whether this request inserted the entry.
        param body: Defines a recipient and communication channel to suppress, release, or check before Leadping sends outreach.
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
    
    def with_url(self,raw_url: str) -> SuppressionsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: SuppressionsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return SuppressionsRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def admin(self) -> AdminRequestBuilder:
        """
        The admin property
        """
        from .admin.admin_request_builder import AdminRequestBuilder

        return AdminRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def all(self) -> AllRequestBuilder:
        """
        The all property
        """
        from .all.all_request_builder import AllRequestBuilder

        return AllRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def check(self) -> CheckRequestBuilder:
        """
        The check property
        """
        from .check.check_request_builder import CheckRequestBuilder

        return CheckRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def release(self) -> ReleaseRequestBuilder:
        """
        The release property
        """
        from .release.release_request_builder import ReleaseRequestBuilder

        return ReleaseRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class SuppressionsRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

