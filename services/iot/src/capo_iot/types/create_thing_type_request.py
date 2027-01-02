"""Generated from Smithy shape ``com.amazonaws.iot#CreateThingTypeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.tag_list
    import capo_iot.types.thing_type_name
    import capo_iot.types.thing_type_properties


class CreateThingTypeRequest(TypedDict, closed=True):
    thing_type_name: "capo_iot.types.thing_type_name.ThingTypeName"
    """<p>The name of the thing type.</p>"""
    thing_type_properties: NotRequired[
        "capo_iot.types.thing_type_properties.ThingTypeProperties"
    ]
    """<p>The ThingTypeProperties for the thing type to create. It contains information about the new thing type including a description, and a list of searchable thing attribute names.</p>"""
    tags: NotRequired["capo_iot.types.tag_list.TagList"]
    """<p>Metadata which can be used to manage the thing type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateThingTypeRequest) -> dict:
    out: dict = {}
    if "thing_type_properties" in value:
        import capo_iot.types.thing_type_properties

        out["thingTypeProperties"] = (
            capo_iot.types.thing_type_properties._serialize_json(
                value["thing_type_properties"]
            )
        )
    if "tags" in value:
        import capo_iot.types.tag_list

        out["tags"] = capo_iot.types.tag_list._serialize_json(value["tags"])
    return out
