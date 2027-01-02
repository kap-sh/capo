"""Generated from Smithy shape ``com.amazonaws.connect#EndpointInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.endpoint_address
    import capo_connect.types.endpoint_display_name
    import capo_connect.types.endpoint_type


class EndpointInfo(TypedDict, closed=True):
    type: NotRequired["capo_connect.types.endpoint_type.EndpointType"]
    """<p>Type of endpoint.</p>"""
    address: NotRequired["capo_connect.types.endpoint_address.EndpointAddress"]
    """<p>Address of the endpoint.</p>"""
    display_name: NotRequired[
        "capo_connect.types.endpoint_display_name.EndpointDisplayName"
    ]
    """<p>Display name of the endpoint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EndpointInfo:
    out: EndpointInfo = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_connect.types.endpoint_type

        out["type"] = capo_connect.types.endpoint_type._deserialize_json(data["Type"])
    if data.get("Address") is not None:
        out["address"] = data["Address"]
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    return out
