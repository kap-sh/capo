"""Generated from Smithy shape ``com.amazonaws.networkmanager#StartRouteAnalysisRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.boolean
    import capo_networkmanager.types.global_network_id
    import capo_networkmanager.types.route_analysis_endpoint_options_specification


class StartRouteAnalysisRequest(TypedDict, closed=True):
    global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId"
    """<p>The ID of the global network.</p>"""
    source: "capo_networkmanager.types.route_analysis_endpoint_options_specification.RouteAnalysisEndpointOptionsSpecification"
    """<p>The source from which traffic originates.</p>"""
    destination: "capo_networkmanager.types.route_analysis_endpoint_options_specification.RouteAnalysisEndpointOptionsSpecification"
    """<p>The destination.</p>"""
    include_return_path: NotRequired["capo_networkmanager.types.boolean.Boolean"]
    """<p>Indicates whether to analyze the return path. The default is <code>false</code>.</p>"""
    use_middleboxes: NotRequired["capo_networkmanager.types.boolean.Boolean"]
    """<p>Indicates whether to include the location of middlebox appliances in the route analysis. The default is <code>false</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartRouteAnalysisRequest) -> dict:
    out: dict = {}
    import capo_networkmanager.types.route_analysis_endpoint_options_specification

    out["Source"] = (
        capo_networkmanager.types.route_analysis_endpoint_options_specification._serialize_json(
            value["source"]
        )
    )
    import capo_networkmanager.types.route_analysis_endpoint_options_specification

    out["Destination"] = (
        capo_networkmanager.types.route_analysis_endpoint_options_specification._serialize_json(
            value["destination"]
        )
    )
    if "include_return_path" in value:
        out["IncludeReturnPath"] = value["include_return_path"]
    if "use_middleboxes" in value:
        out["UseMiddleboxes"] = value["use_middleboxes"]
    return out
