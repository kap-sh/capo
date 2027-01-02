"""Generated from Smithy shape ``com.amazonaws.connect#Endpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.endpoint_address
    import capo_connect.types.endpoint_type


class Endpoint(TypedDict, closed=True):
    type: NotRequired["capo_connect.types.endpoint_type.EndpointType"]
    """<p>Type of the endpoint.</p>"""
    address: NotRequired["capo_connect.types.endpoint_address.EndpointAddress"]
    """<p>Address of the endpoint.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Endpoint) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_connect.types.endpoint_type

        out["Type"] = capo_connect.types.endpoint_type._serialize_json(value["type"])
    if "address" in value:
        out["Address"] = value["address"]
    return out
