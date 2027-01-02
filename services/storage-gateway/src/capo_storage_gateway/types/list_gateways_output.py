"""Generated from Smithy shape ``com.amazonaws.storagegateway#ListGatewaysOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.gateways
    import capo_storage_gateway.types.marker


class ListGatewaysOutput(TypedDict, closed=True):
    gateways: NotRequired["capo_storage_gateway.types.gateways.Gateways"]
    """<p>An array of <a>GatewayInfo</a> objects.</p>"""
    marker: NotRequired["capo_storage_gateway.types.marker.Marker"]
    """<p>Use the marker in your next request to fetch the next set of gateways in the list. If there are no more gateways to list, this field does not appear in the response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListGatewaysOutput:
    out: ListGatewaysOutput = {}  # type: ignore[typeddict-item]
    if data.get("Gateways") is not None:
        import capo_storage_gateway.types.gateways

        out["gateways"] = capo_storage_gateway.types.gateways._deserialize_aws_json_1_1(
            data["Gateways"]
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
