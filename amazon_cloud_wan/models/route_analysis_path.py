from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .path_component import PathComponent, PathComponentDict
from .route_analysis_completion import RouteAnalysisCompletion, RouteAnalysisCompletionDict


class RouteAnalysisPath(SdkBaseModel):
    completion_status: Optional[RouteAnalysisCompletion] = Field(default=UNSET, alias="CompletionStatus")
    path: Optional[list[PathComponent]] = Field(default=UNSET, alias="Path")
    """The route analysis path."""


class RouteAnalysisPathDict(TypedDict):
    completion_status: NotRequired[RouteAnalysisCompletionDict]
    path: NotRequired[list[PathComponentDict]]
