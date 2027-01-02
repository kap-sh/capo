"""Generated from Smithy shape ``com.amazonaws.iot#DescribeThingTypeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.thing_type_arn
    import capo_iot.types.thing_type_id
    import capo_iot.types.thing_type_metadata
    import capo_iot.types.thing_type_name
    import capo_iot.types.thing_type_properties


class DescribeThingTypeResponse(TypedDict, closed=True):
    thing_type_name: NotRequired["capo_iot.types.thing_type_name.ThingTypeName"]
    """<p>The name of the thing type.</p>"""
    thing_type_id: NotRequired["capo_iot.types.thing_type_id.ThingTypeId"]
    """<p>The thing type ID.</p>"""
    thing_type_arn: NotRequired["capo_iot.types.thing_type_arn.ThingTypeArn"]
    """<p>The thing type ARN.</p>"""
    thing_type_properties: NotRequired[
        "capo_iot.types.thing_type_properties.ThingTypeProperties"
    ]
    """<p>The ThingTypeProperties contains information about the thing type including description, a list of searchable thing attribute names, and MQTT5 configuration.</p>"""
    thing_type_metadata: NotRequired[
        "capo_iot.types.thing_type_metadata.ThingTypeMetadata"
    ]
    """<p>The ThingTypeMetadata contains additional information about the thing type including: creation date and time, a value indicating whether the thing type is deprecated, and a date and time when it was deprecated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeThingTypeResponse:
    out: DescribeThingTypeResponse = {}  # type: ignore[typeddict-item]
    if data.get("thingTypeName") is not None:
        out["thing_type_name"] = data["thingTypeName"]
    if data.get("thingTypeId") is not None:
        out["thing_type_id"] = data["thingTypeId"]
    if data.get("thingTypeArn") is not None:
        out["thing_type_arn"] = data["thingTypeArn"]
    if data.get("thingTypeProperties") is not None:
        import capo_iot.types.thing_type_properties

        out["thing_type_properties"] = (
            capo_iot.types.thing_type_properties._deserialize_json(
                data["thingTypeProperties"]
            )
        )
    if data.get("thingTypeMetadata") is not None:
        import capo_iot.types.thing_type_metadata

        out["thing_type_metadata"] = (
            capo_iot.types.thing_type_metadata._deserialize_json(
                data["thingTypeMetadata"]
            )
        )
    return out
