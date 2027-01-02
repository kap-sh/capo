"""Generated from Smithy shape ``com.amazonaws.iot#CreateThingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.thing_arn
    import capo_iot.types.thing_id
    import capo_iot.types.thing_name


class CreateThingResponse(TypedDict, closed=True):
    thing_name: NotRequired["capo_iot.types.thing_name.ThingName"]
    """<p>The name of the new thing.</p>"""
    thing_arn: NotRequired["capo_iot.types.thing_arn.ThingArn"]
    """<p>The ARN of the new thing.</p>"""
    thing_id: NotRequired["capo_iot.types.thing_id.ThingId"]
    """<p>The thing ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateThingResponse:
    out: CreateThingResponse = {}  # type: ignore[typeddict-item]
    if data.get("thingName") is not None:
        out["thing_name"] = data["thingName"]
    if data.get("thingArn") is not None:
        out["thing_arn"] = data["thingArn"]
    if data.get("thingId") is not None:
        out["thing_id"] = data["thingId"]
    return out
