"""Generated from Smithy shape ``com.amazonaws.backupexternal#ServerFilesystemPreBackupScript``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.server_filesystem_backup_script_path
    import capo_backup_external.types.string_max256


class ServerFilesystemPreBackupScript(TypedDict, closed=True):
    continue_backup_on_script_failure: "bool"
    """Specifies whether to continue the backup if the pre-backup script fails."""
    script_params: NotRequired["capo_backup_external.types.string_max256.StringMax256"]
    """The parameters to pass to the backup script."""
    script_path: "capo_backup_external.types.server_filesystem_backup_script_path.ServerFilesystemBackupScriptPath"
    timeout_in_minutes: NotRequired["int"]
    """The timeout for the backup script, in minutes."""


# --- restJson1 ser/de ---
def _serialize_json(value: ServerFilesystemPreBackupScript) -> dict:
    out: dict = {}
    out["ContinueBackupOnScriptFailure"] = value["continue_backup_on_script_failure"]
    if "script_params" in value:
        out["ScriptParams"] = value["script_params"]
    out["ScriptPath"] = value["script_path"]
    if "timeout_in_minutes" in value:
        out["TimeoutInMinutes"] = value["timeout_in_minutes"]
    return out


def _deserialize_json(data: dict) -> ServerFilesystemPreBackupScript:
    out: ServerFilesystemPreBackupScript = {}  # type: ignore[typeddict-item]
    if data.get("ContinueBackupOnScriptFailure") is not None:
        out["continue_backup_on_script_failure"] = data["ContinueBackupOnScriptFailure"]
    else:
        out["continue_backup_on_script_failure"] = False
    if data.get("ScriptParams") is not None:
        out["script_params"] = data["ScriptParams"]
    if data.get("ScriptPath") is not None:
        out["script_path"] = data["ScriptPath"]
    else:
        out["script_path"] = ""
    if data.get("TimeoutInMinutes") is not None:
        out["timeout_in_minutes"] = data["TimeoutInMinutes"]
    return out
