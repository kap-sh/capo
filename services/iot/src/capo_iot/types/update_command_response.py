"""Generated from Smithy shape ``com.amazonaws.iot#UpdateCommandResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.command_description
    import capo_iot.types.command_id
    import capo_iot.types.date_type
    import capo_iot.types.deprecation_flag
    import capo_iot.types.display_name


class UpdateCommandResponse(TypedDict, closed=True):
    command_id: NotRequired["capo_iot.types.command_id.CommandId"]
    """<p>The unique identifier of the command.</p>"""
    display_name: NotRequired["capo_iot.types.display_name.DisplayName"]
    """<p>The updated user-friendly display name in the console for the command.</p>"""
    description: NotRequired["capo_iot.types.command_description.CommandDescription"]
    """<p>The updated text description of the command.</p>"""
    deprecated: NotRequired["capo_iot.types.deprecation_flag.DeprecationFlag"]
    """<p>The boolean that indicates whether the command was deprecated.</p>"""
    last_updated_at: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The date and time (epoch timestamp in seconds) when the command was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateCommandResponse:
    out: UpdateCommandResponse = {}  # type: ignore[typeddict-item]
    if data.get("commandId") is not None:
        out["command_id"] = data["commandId"]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("deprecated") is not None:
        out["deprecated"] = data["deprecated"]
    if data.get("lastUpdatedAt") is not None:
        import capo_iot.types.date_type

        out["last_updated_at"] = capo_iot.types.date_type._deserialize_json(
            data["lastUpdatedAt"]
        )
    return out
