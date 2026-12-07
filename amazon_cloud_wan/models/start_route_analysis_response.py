from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_analysis import RouteAnalysis, RouteAnalysisDict


class StartRouteAnalysisResponse(SdkBaseModel):
    route_analysis: Optional[RouteAnalysis] = Field(default=UNSET, alias="RouteAnalysis")


class StartRouteAnalysisResponseDict(TypedDict):
    route_analysis: NotRequired[RouteAnalysisDict]
