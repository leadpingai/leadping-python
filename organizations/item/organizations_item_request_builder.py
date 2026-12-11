from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .calling.calling_request_builder import CallingRequestBuilder

class OrganizationsItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /organizations/{id}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new OrganizationsItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/organizations/{id}", path_parameters)
    
    @property
    def calling(self) -> CallingRequestBuilder:
        """
        The calling property
        """
        from .calling.calling_request_builder import CallingRequestBuilder

        return CallingRequestBuilder(self.request_adapter, self.path_parameters)
    

