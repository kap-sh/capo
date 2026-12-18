"""Generated from Smithy shape ``com.amazonaws.iotdataplane#GetThingShadowRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_data_plane.types.shadow_name
    import capo_iot_data_plane.types.thing_name


class GetThingShadowRequest(TypedDict, closed=True):
    thing_name: "capo_iot_data_plane.types.thing_name.ThingName"
    """<p>The name of the thing.</p>"""
    shadow_name: NotRequired["capo_iot_data_plane.types.shadow_name.ShadowName"]
    """<p>The name of the shadow.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetThingShadowRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetThingShadowRequest:
    out: GetThingShadowRequest = {}  # type: ignore[typeddict-item]
    if data.get("thingName") is not None:
        out["thing_name"] = data["thingName"]
    else:
        out["thing_name"] = ""
    if data.get("shadowName") is not None:
        out["shadow_name"] = data["shadowName"]
    return out
