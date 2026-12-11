from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .cancel.cancel_request_builder import CancelRequestBuilder
    from .rewrite.rewrite_request_builder import RewriteRequestBuilder

class WithSmsEventItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /sms/{smsEventId}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithSmsEventItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/sms/{smsEventId}", path_parameters)
    
    @property
    def cancel(self) -> CancelRequestBuilder:
        """
        The cancel property
        """
        from .cancel.cancel_request_builder import CancelRequestBuilder

        return CancelRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def rewrite(self) -> RewriteRequestBuilder:
        """
        The rewrite property
        """
        from .rewrite.rewrite_request_builder import RewriteRequestBuilder

        return RewriteRequestBuilder(self.request_adapter, self.path_parameters)
    

