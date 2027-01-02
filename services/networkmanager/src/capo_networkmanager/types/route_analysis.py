"""Generated from Smithy shape ``com.amazonaws.networkmanager#RouteAnalysis``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.aws_account_id
    import capo_networkmanager.types.boolean
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.date_time
    import capo_networkmanager.types.global_network_id
    import capo_networkmanager.types.route_analysis_endpoint_options
    import capo_networkmanager.types.route_analysis_path
    import capo_networkmanager.types.route_analysis_status


class RouteAnalysis(TypedDict, closed=True):
    global_network_id: NotRequired[
        "capo_networkmanager.types.global_network_id.GlobalNetworkId"
    ]
    """<p>The ID of the global network.</p>"""
    owner_account_id: NotRequired[
        "capo_networkmanager.types.aws_account_id.AWSAccountId"
    ]
    """<p>The ID of the AWS account that created the route analysis.</p>"""
    route_analysis_id: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The ID of the route analysis.</p>"""
    start_timestamp: NotRequired["capo_networkmanager.types.date_time.DateTime"]
    """<p>The time that the analysis started.</p>"""
    status: NotRequired[
        "capo_networkmanager.types.route_analysis_status.RouteAnalysisStatus"
    ]
    """<p>The status of the route analysis.</p>"""
    source: NotRequired[
        "capo_networkmanager.types.route_analysis_endpoint_options.RouteAnalysisEndpointOptions"
    ]
    """<p>The source.</p>"""
    destination: NotRequired[
        "capo_networkmanager.types.route_analysis_endpoint_options.RouteAnalysisEndpointOptions"
    ]
    """<p>The destination.</p>"""
    include_return_path: "capo_networkmanager.types.boolean.Boolean"
    """<p>Indicates whether to analyze the return path. The return path is not analyzed if the forward path analysis does not succeed.</p>"""
    use_middleboxes: "capo_networkmanager.types.boolean.Boolean"
    """<p>Indicates whether to include the location of middlebox appliances in the route analysis.</p>"""
    forward_path: NotRequired[
        "capo_networkmanager.types.route_analysis_path.RouteAnalysisPath"
    ]
    """<p>The forward path.</p>"""
    return_path: NotRequired[
        "capo_networkmanager.types.route_analysis_path.RouteAnalysisPath"
    ]
    """<p>The return path.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RouteAnalysis:
    out: RouteAnalysis = {}  # type: ignore[typeddict-item]
    if data.get("GlobalNetworkId") is not None:
        out["global_network_id"] = data["GlobalNetworkId"]
    if data.get("OwnerAccountId") is not None:
        out["owner_account_id"] = data["OwnerAccountId"]
    if data.get("RouteAnalysisId") is not None:
        out["route_analysis_id"] = data["RouteAnalysisId"]
    if data.get("StartTimestamp") is not None:
        import capo_networkmanager.types.date_time

        out["start_timestamp"] = capo_networkmanager.types.date_time._deserialize_json(
            data["StartTimestamp"]
        )
    if data.get("Status") is not None:
        import capo_networkmanager.types.route_analysis_status

        out["status"] = (
            capo_networkmanager.types.route_analysis_status._deserialize_json(
                data["Status"]
            )
        )
    if data.get("Source") is not None:
        import capo_networkmanager.types.route_analysis_endpoint_options

        out["source"] = (
            capo_networkmanager.types.route_analysis_endpoint_options._deserialize_json(
                data["Source"]
            )
        )
    if data.get("Destination") is not None:
        import capo_networkmanager.types.route_analysis_endpoint_options

        out["destination"] = (
            capo_networkmanager.types.route_analysis_endpoint_options._deserialize_json(
                data["Destination"]
            )
        )
    if data.get("IncludeReturnPath") is not None:
        out["include_return_path"] = data["IncludeReturnPath"]
    else:
        out["include_return_path"] = False
    if data.get("UseMiddleboxes") is not None:
        out["use_middleboxes"] = data["UseMiddleboxes"]
    else:
        out["use_middleboxes"] = False
    if data.get("ForwardPath") is not None:
        import capo_networkmanager.types.route_analysis_path

        out["forward_path"] = (
            capo_networkmanager.types.route_analysis_path._deserialize_json(
                data["ForwardPath"]
            )
        )
    if data.get("ReturnPath") is not None:
        import capo_networkmanager.types.route_analysis_path

        out["return_path"] = (
            capo_networkmanager.types.route_analysis_path._deserialize_json(
                data["ReturnPath"]
            )
        )
    return out
