"""Generated from Smithy shape ``com.amazonaws.iot#UpdateCommandRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.command_description
    import capo_iot.types.command_id
    import capo_iot.types.deprecation_flag
    import capo_iot.types.display_name


class UpdateCommandRequest(TypedDict, closed=True):
    command_id: "capo_iot.types.command_id.CommandId"
    """<p>The unique identifier of the command to be updated.</p>"""
    display_name: NotRequired["capo_iot.types.display_name.DisplayName"]
    """<p>The new user-friendly name to use in the console for the command.</p>"""
    description: NotRequired["capo_iot.types.command_description.CommandDescription"]
    """<p>A short text description of the command.</p>"""
    deprecated: NotRequired["capo_iot.types.deprecation_flag.DeprecationFlag"]
    """<p>A boolean that you can use to specify whether to deprecate a command.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateCommandRequest) -> dict:
    out: dict = {}
    if "display_name" in value:
        out["displayName"] = value["display_name"]
    if "description" in value:
        out["description"] = value["description"]
    if "deprecated" in value:
        out["deprecated"] = value["deprecated"]
    return out


def deserialize_json(data: dict) -> UpdateCommandRequest:
    out: UpdateCommandRequest = {}  # type: ignore[typeddict-item]
    if data.get("commandId") is not None:
        out["command_id"] = data["commandId"]
    else:
        out["command_id"] = ""
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("deprecated") is not None:
        out["deprecated"] = data["deprecated"]
    return out
