"""Generated from Smithy shape ``com.amazonaws.iot#DescribeEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.endpoint_address


class DescribeEndpointResponse(TypedDict, closed=True):
    endpoint_address: NotRequired["capo_iot.types.endpoint_address.EndpointAddress"]
    """<p>The endpoint. The format of the endpoint is as follows: <i>identifier</i>.iot.<i>region</i>.amazonaws.com.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeEndpointResponse:
    out: DescribeEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("endpointAddress") is not None:
        out["endpoint_address"] = data["endpointAddress"]
    return out
