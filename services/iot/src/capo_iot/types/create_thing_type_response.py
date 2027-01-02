"""Generated from Smithy shape ``com.amazonaws.iot#CreateThingTypeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.thing_type_arn
    import capo_iot.types.thing_type_id
    import capo_iot.types.thing_type_name


class CreateThingTypeResponse(TypedDict, closed=True):
    thing_type_name: NotRequired["capo_iot.types.thing_type_name.ThingTypeName"]
    """<p>The name of the thing type.</p>"""
    thing_type_arn: NotRequired["capo_iot.types.thing_type_arn.ThingTypeArn"]
    """<p>The Amazon Resource Name (ARN) of the thing type.</p>"""
    thing_type_id: NotRequired["capo_iot.types.thing_type_id.ThingTypeId"]
    """<p>The thing type ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateThingTypeResponse:
    out: CreateThingTypeResponse = {}  # type: ignore[typeddict-item]
    if data.get("thingTypeName") is not None:
        out["thing_type_name"] = data["thingTypeName"]
    if data.get("thingTypeArn") is not None:
        out["thing_type_arn"] = data["thingTypeArn"]
    if data.get("thingTypeId") is not None:
        out["thing_type_id"] = data["thingTypeId"]
    return out
