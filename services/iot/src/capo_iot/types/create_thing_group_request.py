"""Generated from Smithy shape ``com.amazonaws.iot#CreateThingGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.tag_list
    import capo_iot.types.thing_group_name
    import capo_iot.types.thing_group_properties


class CreateThingGroupRequest(TypedDict, closed=True):
    thing_group_name: "capo_iot.types.thing_group_name.ThingGroupName"
    """<p>The thing group name to create.</p>"""
    parent_group_name: NotRequired["capo_iot.types.thing_group_name.ThingGroupName"]
    """<p>The name of the parent thing group.</p>"""
    thing_group_properties: NotRequired[
        "capo_iot.types.thing_group_properties.ThingGroupProperties"
    ]
    """<p>The thing group properties.</p>"""
    tags: NotRequired["capo_iot.types.tag_list.TagList"]
    """<p>Metadata which can be used to manage the thing group.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateThingGroupRequest) -> dict:
    out: dict = {}
    if "parent_group_name" in value:
        out["parentGroupName"] = value["parent_group_name"]
    if "thing_group_properties" in value:
        import capo_iot.types.thing_group_properties

        out["thingGroupProperties"] = (
            capo_iot.types.thing_group_properties._serialize_json(
                value["thing_group_properties"]
            )
        )
    if "tags" in value:
        import capo_iot.types.tag_list

        out["tags"] = capo_iot.types.tag_list._serialize_json(value["tags"])
    return out
