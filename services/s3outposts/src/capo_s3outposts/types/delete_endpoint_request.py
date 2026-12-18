"""Generated from Smithy shape ``com.amazonaws.s3outposts#DeleteEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_s3outposts.types.endpoint_id
    import capo_s3outposts.types.outpost_id


class DeleteEndpointRequest(TypedDict, closed=True):
    endpoint_id: "capo_s3outposts.types.endpoint_id.EndpointId"
    """<p>The ID of the endpoint.</p>"""
    outpost_id: "capo_s3outposts.types.outpost_id.OutpostId"
    """<p>The ID of the Outposts. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteEndpointRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteEndpointRequest:
    out: DeleteEndpointRequest = {}  # type: ignore[typeddict-item]
    if data.get("EndpointId") is not None:
        out["endpoint_id"] = data["EndpointId"]
    else:
        out["endpoint_id"] = ""
    if data.get("OutpostId") is not None:
        out["outpost_id"] = data["OutpostId"]
    else:
        out["outpost_id"] = ""
    return out
