"""Generated from Smithy shape ``com.amazonaws.iot#ThingGroupProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.attribute_payload
    import capo_iot.types.thing_group_description


class ThingGroupProperties(TypedDict, closed=True):
    thing_group_description: NotRequired[
        "capo_iot.types.thing_group_description.ThingGroupDescription"
    ]
    """<p>The thing group description.</p>"""
    attribute_payload: NotRequired["capo_iot.types.attribute_payload.AttributePayload"]
    """<p>The thing group attributes in JSON format.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ThingGroupProperties) -> dict:
    out: dict = {}
    if "thing_group_description" in value:
        out["thingGroupDescription"] = value["thing_group_description"]
    if "attribute_payload" in value:
        import capo_iot.types.attribute_payload

        out["attributePayload"] = capo_iot.types.attribute_payload._serialize_json(
            value["attribute_payload"]
        )
    return out


def _deserialize_json(data: dict) -> ThingGroupProperties:
    out: ThingGroupProperties = {}  # type: ignore[typeddict-item]
    if data.get("thingGroupDescription") is not None:
        out["thing_group_description"] = data["thingGroupDescription"]
    if data.get("attributePayload") is not None:
        import capo_iot.types.attribute_payload

        out["attribute_payload"] = capo_iot.types.attribute_payload._deserialize_json(
            data["attributePayload"]
        )
    return out
