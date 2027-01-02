"""Generated from Smithy shape ``com.amazonaws.iot#UpdateThingGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.optional_version
    import capo_iot.types.thing_group_name
    import capo_iot.types.thing_group_properties


class UpdateThingGroupRequest(TypedDict, closed=True):
    thing_group_name: "capo_iot.types.thing_group_name.ThingGroupName"
    """<p>The thing group to update.</p>"""
    thing_group_properties: "capo_iot.types.thing_group_properties.ThingGroupProperties"
    """<p>The thing group properties.</p>"""
    expected_version: NotRequired["capo_iot.types.optional_version.OptionalVersion"]
    """<p>The expected version of the thing group. If this does not match the version of the thing group being updated, the update will fail.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateThingGroupRequest) -> dict:
    out: dict = {}
    import capo_iot.types.thing_group_properties

    out["thingGroupProperties"] = capo_iot.types.thing_group_properties._serialize_json(
        value["thing_group_properties"]
    )
    if "expected_version" in value:
        out["expectedVersion"] = value["expected_version"]
    return out
