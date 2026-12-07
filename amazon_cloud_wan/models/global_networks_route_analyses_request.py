from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_analysis_endpoint_options_specification import (
    RouteAnalysisEndpointOptionsSpecification,
    RouteAnalysisEndpointOptionsSpecificationDict,
)


class GlobalNetworksRouteAnalysesRequest(SdkBaseModel):
    source: RouteAnalysisEndpointOptionsSpecification = Field(alias="Source")
    destination: RouteAnalysisEndpointOptionsSpecification = Field(alias="Destination")
    include_return_path: Optional[bool] = Field(default=UNSET, alias="IncludeReturnPath")
    """Indicates whether to analyze the return path. The default is false."""

    use_middleboxes: Optional[bool] = Field(default=UNSET, alias="UseMiddleboxes")
    """Indicates whether to include the location of middlebox appliances in the route analysis. The default is false."""


class GlobalNetworksRouteAnalysesRequestDict(TypedDict):
    source: RouteAnalysisEndpointOptionsSpecificationDict
    destination: RouteAnalysisEndpointOptionsSpecificationDict
    include_return_path: NotRequired[bool]
    use_middleboxes: NotRequired[bool]
