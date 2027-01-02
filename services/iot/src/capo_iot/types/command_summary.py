"""Generated from Smithy shape ``com.amazonaws.iot#CommandSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.boolean_wrapper_object
    import capo_iot.types.command_arn
    import capo_iot.types.command_id
    import capo_iot.types.date_type
    import capo_iot.types.deprecation_flag
    import capo_iot.types.display_name


class CommandSummary(TypedDict, closed=True):
    command_arn: NotRequired["capo_iot.types.command_arn.CommandArn"]
    """<p>The Amazon Resource Name (ARN) of the command.</p>"""
    command_id: NotRequired["capo_iot.types.command_id.CommandId"]
    """<p>The unique identifier of the command.</p>"""
    display_name: NotRequired["capo_iot.types.display_name.DisplayName"]
    """<p>The display name of the command.</p>"""
    deprecated: NotRequired["capo_iot.types.deprecation_flag.DeprecationFlag"]
    """<p>Indicates whether the command has been deprecated.</p>"""
    created_at: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The timestamp, when the command was created.</p>"""
    last_updated_at: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The timestamp, when the command was last updated.</p>"""
    pending_deletion: NotRequired[
        "capo_iot.types.boolean_wrapper_object.BooleanWrapperObject"
    ]
    """<p>Indicates whether the command is pending deletion.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CommandSummary:
    out: CommandSummary = {}  # type: ignore[typeddict-item]
    if data.get("commandArn") is not None:
        out["command_arn"] = data["commandArn"]
    if data.get("commandId") is not None:
        out["command_id"] = data["commandId"]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("deprecated") is not None:
        out["deprecated"] = data["deprecated"]
    if data.get("createdAt") is not None:
        import capo_iot.types.date_type

        out["created_at"] = capo_iot.types.date_type._deserialize_json(
            data["createdAt"]
        )
    if data.get("lastUpdatedAt") is not None:
        import capo_iot.types.date_type

        out["last_updated_at"] = capo_iot.types.date_type._deserialize_json(
            data["lastUpdatedAt"]
        )
    if data.get("pendingDeletion") is not None:
        out["pending_deletion"] = data["pendingDeletion"]
    return out
