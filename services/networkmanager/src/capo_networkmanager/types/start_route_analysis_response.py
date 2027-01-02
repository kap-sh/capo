"""Generated from Smithy shape ``com.amazonaws.networkmanager#StartRouteAnalysisResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.route_analysis


class StartRouteAnalysisResponse(TypedDict, closed=True):
    route_analysis: NotRequired[
        "capo_networkmanager.types.route_analysis.RouteAnalysis"
    ]
    """<p>The route analysis.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartRouteAnalysisResponse:
    out: StartRouteAnalysisResponse = {}  # type: ignore[typeddict-item]
    if data.get("RouteAnalysis") is not None:
        import capo_networkmanager.types.route_analysis

        out["route_analysis"] = (
            capo_networkmanager.types.route_analysis._deserialize_json(
                data["RouteAnalysis"]
            )
        )
    return out
