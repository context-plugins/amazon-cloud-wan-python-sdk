from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_route_analysis import StatusRouteAnalysisOrStr
from .route_analysis_endpoint_options import RouteAnalysisEndpointOptions, RouteAnalysisEndpointOptionsDict
from .route_analysis_path import RouteAnalysisPath, RouteAnalysisPathDict


class RouteAnalysis(SdkBaseModel):
    global_network_id: Optional[str] = Field(default=UNSET, alias="GlobalNetworkId")
    """The ID of the global network."""

    owner_account_id: Optional[str] = Field(default=UNSET, alias="OwnerAccountId")
    """The ID of the AWS account that created the route analysis."""

    route_analysis_id: Optional[str] = Field(default=UNSET, alias="RouteAnalysisId")
    """The ID of the route analysis."""

    start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTimestamp")
    """The time that the analysis started."""

    status: Optional[StatusRouteAnalysisOrStr] = Field(default=UNSET, alias="Status")
    """The status of the route analysis."""

    source: Optional[RouteAnalysisEndpointOptions] = Field(default=UNSET, alias="Source")
    destination: Optional[RouteAnalysisEndpointOptions] = Field(default=UNSET, alias="Destination")
    include_return_path: Optional[bool] = Field(default=UNSET, alias="IncludeReturnPath")
    """Indicates whether to analyze the return path. The return path is not analyzed if the forward path analysis does
    not succeed."""

    use_middleboxes: Optional[bool] = Field(default=UNSET, alias="UseMiddleboxes")
    """Indicates whether to include the location of middlebox appliances in the route analysis."""

    forward_path: Optional[RouteAnalysisPath] = Field(default=UNSET, alias="ForwardPath")
    return_path: Optional[RouteAnalysisPath] = Field(default=UNSET, alias="ReturnPath")


class RouteAnalysisDict(TypedDict):
    global_network_id: NotRequired[str]
    owner_account_id: NotRequired[str]
    route_analysis_id: NotRequired[str]
    start_timestamp: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusRouteAnalysisOrStr]
    source: NotRequired[RouteAnalysisEndpointOptionsDict]
    destination: NotRequired[RouteAnalysisEndpointOptionsDict]
    include_return_path: NotRequired[bool]
    use_middleboxes: NotRequired[bool]
    forward_path: NotRequired[RouteAnalysisPathDict]
    return_path: NotRequired[RouteAnalysisPathDict]
