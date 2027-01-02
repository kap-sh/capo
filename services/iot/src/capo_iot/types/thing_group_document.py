"""Generated from Smithy shape ``com.amazonaws.iot#ThingGroupDocument``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.attributes
    import capo_iot.types.thing_group_description
    import capo_iot.types.thing_group_id
    import capo_iot.types.thing_group_name
    import capo_iot.types.thing_group_name_list


class ThingGroupDocument(TypedDict, closed=True):
    thing_group_name: NotRequired["capo_iot.types.thing_group_name.ThingGroupName"]
    """<p>The thing group name.</p>"""
    thing_group_id: NotRequired["capo_iot.types.thing_group_id.ThingGroupId"]
    """<p>The thing group ID.</p>"""
    thing_group_description: NotRequired[
        "capo_iot.types.thing_group_description.ThingGroupDescription"
    ]
    """<p>The thing group description.</p>"""
    attributes: NotRequired["capo_iot.types.attributes.Attributes"]
    """<p>The thing group attributes.</p>"""
    parent_group_names: NotRequired[
        "capo_iot.types.thing_group_name_list.ThingGroupNameList"
    ]
    """<p>Parent group names.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ThingGroupDocument:
    out: ThingGroupDocument = {}  # type: ignore[typeddict-item]
    if data.get("thingGroupName") is not None:
        out["thing_group_name"] = data["thingGroupName"]
    if data.get("thingGroupId") is not None:
        out["thing_group_id"] = data["thingGroupId"]
    if data.get("thingGroupDescription") is not None:
        out["thing_group_description"] = data["thingGroupDescription"]
    if data.get("attributes") is not None:
        import capo_iot.types.attributes

        out["attributes"] = capo_iot.types.attributes._deserialize_json(
            data["attributes"]
        )
    if data.get("parentGroupNames") is not None:
        import capo_iot.types.thing_group_name_list

        out["parent_group_names"] = (
            capo_iot.types.thing_group_name_list._deserialize_json(
                data["parentGroupNames"]
            )
        )
    return out
