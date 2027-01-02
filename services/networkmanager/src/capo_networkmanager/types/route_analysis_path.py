"""Generated from Smithy shape ``com.amazonaws.networkmanager#RouteAnalysisPath``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.path_component_list
    import capo_networkmanager.types.route_analysis_completion


class RouteAnalysisPath(TypedDict, closed=True):
    completion_status: NotRequired[
        "capo_networkmanager.types.route_analysis_completion.RouteAnalysisCompletion"
    ]
    """<p>The status of the analysis at completion.</p>"""
    path: NotRequired["capo_networkmanager.types.path_component_list.PathComponentList"]
    """<p>The route analysis path.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RouteAnalysisPath:
    out: RouteAnalysisPath = {}  # type: ignore[typeddict-item]
    if data.get("CompletionStatus") is not None:
        import capo_networkmanager.types.route_analysis_completion

        out["completion_status"] = (
            capo_networkmanager.types.route_analysis_completion._deserialize_json(
                data["CompletionStatus"]
            )
        )
    if data.get("Path") is not None:
        import capo_networkmanager.types.path_component_list

        out["path"] = capo_networkmanager.types.path_component_list._deserialize_json(
            data["Path"]
        )
    return out
