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
def serialize_json(value: CreateThingGroupRequest) -> dict:
    out: dict = {}
    if "parent_group_name" in value:
        out["parentGroupName"] = value["parent_group_name"]
    if "thing_group_properties" in value:
        import capo_iot.types.thing_group_properties

        out["thingGroupProperties"] = (
            capo_iot.types.thing_group_properties.serialize_json(
                value["thing_group_properties"]
            )
        )
    if "tags" in value:
        import capo_iot.types.tag_list

        out["tags"] = capo_iot.types.tag_list.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> CreateThingGroupRequest:
    out: CreateThingGroupRequest = {}  # type: ignore[typeddict-item]
    if data.get("thingGroupName") is not None:
        out["thing_group_name"] = data["thingGroupName"]
    else:
        out["thing_group_name"] = ""
    if data.get("parentGroupName") is not None:
        out["parent_group_name"] = data["parentGroupName"]
    if data.get("thingGroupProperties") is not None:
        import capo_iot.types.thing_group_properties

        out["thing_group_properties"] = (
            capo_iot.types.thing_group_properties.deserialize_json(
                data["thingGroupProperties"]
            )
        )
    if data.get("tags") is not None:
        import capo_iot.types.tag_list

        out["tags"] = capo_iot.types.tag_list.deserialize_json(data["tags"])
    return out
