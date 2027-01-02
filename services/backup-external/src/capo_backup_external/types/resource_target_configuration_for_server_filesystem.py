"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceTargetConfigurationForServerFilesystem``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.server_filesystem_backup_consistency
    import capo_backup_external.types.server_filesystem_post_backup_script
    import capo_backup_external.types.server_filesystem_pre_backup_script


class ResourceTargetConfigurationForServerFilesystem(TypedDict, closed=True):
    backup_consistency: NotRequired[
        "capo_backup_external.types.server_filesystem_backup_consistency.ServerFilesystemBackupConsistency"
    ]
    post_backup_script: NotRequired[
        "capo_backup_external.types.server_filesystem_post_backup_script.ServerFilesystemPostBackupScript"
    ]
    pre_backup_script: NotRequired[
        "capo_backup_external.types.server_filesystem_pre_backup_script.ServerFilesystemPreBackupScript"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceTargetConfigurationForServerFilesystem) -> dict:
    out: dict = {}
    if "backup_consistency" in value:
        import capo_backup_external.types.server_filesystem_backup_consistency

        out["BackupConsistency"] = (
            capo_backup_external.types.server_filesystem_backup_consistency._serialize_json(
                value["backup_consistency"]
            )
        )
    if "post_backup_script" in value:
        import capo_backup_external.types.server_filesystem_post_backup_script

        out["PostBackupScript"] = (
            capo_backup_external.types.server_filesystem_post_backup_script._serialize_json(
                value["post_backup_script"]
            )
        )
    if "pre_backup_script" in value:
        import capo_backup_external.types.server_filesystem_pre_backup_script

        out["PreBackupScript"] = (
            capo_backup_external.types.server_filesystem_pre_backup_script._serialize_json(
                value["pre_backup_script"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ResourceTargetConfigurationForServerFilesystem:
    out: ResourceTargetConfigurationForServerFilesystem = {}  # type: ignore[typeddict-item]
    if data.get("BackupConsistency") is not None:
        import capo_backup_external.types.server_filesystem_backup_consistency

        out["backup_consistency"] = (
            capo_backup_external.types.server_filesystem_backup_consistency._deserialize_json(
                data["BackupConsistency"]
            )
        )
    if data.get("PostBackupScript") is not None:
        import capo_backup_external.types.server_filesystem_post_backup_script

        out["post_backup_script"] = (
            capo_backup_external.types.server_filesystem_post_backup_script._deserialize_json(
                data["PostBackupScript"]
            )
        )
    if data.get("PreBackupScript") is not None:
        import capo_backup_external.types.server_filesystem_pre_backup_script

        out["pre_backup_script"] = (
            capo_backup_external.types.server_filesystem_pre_backup_script._deserialize_json(
                data["PreBackupScript"]
            )
        )
    return out


def _redact_sensitive(
    value: ResourceTargetConfigurationForServerFilesystem,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "post_backup_script" in value:
        out["post_backup_script"] = "*** Sensitive Data Redacted ***"
    if "pre_backup_script" in value:
        out["pre_backup_script"] = "*** Sensitive Data Redacted ***"
    return out
