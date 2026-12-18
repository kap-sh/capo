"""Generated from Smithy shape ``com.amazonaws.iot#UpdateThingGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iot.errors import DeserializationError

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
def serialize_json(value: UpdateThingGroupRequest) -> dict:
    out: dict = {}
    import capo_iot.types.thing_group_properties

    out["thingGroupProperties"] = capo_iot.types.thing_group_properties.serialize_json(
        value["thing_group_properties"]
    )
    if "expected_version" in value:
        out["expectedVersion"] = value["expected_version"]
    return out


def deserialize_json(data: dict) -> UpdateThingGroupRequest:
    out: UpdateThingGroupRequest = {}  # type: ignore[typeddict-item]
    if data.get("thingGroupName") is not None:
        out["thing_group_name"] = data["thingGroupName"]
    else:
        out["thing_group_name"] = ""
    if data.get("thingGroupProperties") is not None:
        import capo_iot.types.thing_group_properties

        out["thing_group_properties"] = (
            capo_iot.types.thing_group_properties.deserialize_json(
                data["thingGroupProperties"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateThingGroupRequest.thing_group_properties required"
        )
    if data.get("expectedVersion") is not None:
        out["expected_version"] = data["expectedVersion"]
    return out
