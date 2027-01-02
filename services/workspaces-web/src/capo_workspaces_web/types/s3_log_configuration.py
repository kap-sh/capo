"""Generated from Smithy shape ``com.amazonaws.workspacesweb#S3LogConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.folder_structure
    import capo_workspaces_web.types.log_file_format
    import capo_workspaces_web.types.s3_bucket
    import capo_workspaces_web.types.s3_bucket_owner
    import capo_workspaces_web.types.s3_key_prefix


class S3LogConfiguration(TypedDict, closed=True):
    bucket: "capo_workspaces_web.types.s3_bucket.S3Bucket"
    """<p>The S3 bucket name where logs are delivered.</p>"""
    key_prefix: NotRequired["capo_workspaces_web.types.s3_key_prefix.S3KeyPrefix"]
    """<p>The S3 path prefix that determines where log files are stored.</p>"""
    bucket_owner: NotRequired["capo_workspaces_web.types.s3_bucket_owner.S3BucketOwner"]
    """<p>The expected bucket owner of the target S3 bucket. The caller must have permissions to write to the target bucket.</p>"""
    log_file_format: "capo_workspaces_web.types.log_file_format.LogFileFormat"
    """<p>The format of the LogFile that is written to S3.</p>"""
    folder_structure: "capo_workspaces_web.types.folder_structure.FolderStructure"
    """<p>The folder structure that defines the organizational structure for log files in S3.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: S3LogConfiguration) -> dict:
    out: dict = {}
    out["bucket"] = value["bucket"]
    if "key_prefix" in value:
        out["keyPrefix"] = value["key_prefix"]
    if "bucket_owner" in value:
        out["bucketOwner"] = value["bucket_owner"]
    import capo_workspaces_web.types.log_file_format

    out["logFileFormat"] = capo_workspaces_web.types.log_file_format._serialize_json(
        value["log_file_format"]
    )
    import capo_workspaces_web.types.folder_structure

    out["folderStructure"] = capo_workspaces_web.types.folder_structure._serialize_json(
        value["folder_structure"]
    )
    return out


def _deserialize_json(data: dict) -> S3LogConfiguration:
    out: S3LogConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("bucket") is not None:
        out["bucket"] = data["bucket"]
    else:
        out["bucket"] = ""
    if data.get("keyPrefix") is not None:
        out["key_prefix"] = data["keyPrefix"]
    if data.get("bucketOwner") is not None:
        out["bucket_owner"] = data["bucketOwner"]
    if data.get("logFileFormat") is not None:
        import capo_workspaces_web.types.log_file_format

        out["log_file_format"] = (
            capo_workspaces_web.types.log_file_format._deserialize_json(
                data["logFileFormat"]
            )
        )
    else:
        import typing

        out["log_file_format"] = typing.cast(
            "capo_workspaces_web.types.log_file_format.LogFileFormat", ""
        )
    if data.get("folderStructure") is not None:
        import capo_workspaces_web.types.folder_structure

        out["folder_structure"] = (
            capo_workspaces_web.types.folder_structure._deserialize_json(
                data["folderStructure"]
            )
        )
    else:
        import typing

        out["folder_structure"] = typing.cast(
            "capo_workspaces_web.types.folder_structure.FolderStructure", ""
        )
    return out


def _redact_sensitive(value: S3LogConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "bucket" in value:
        out["bucket"] = "*** Sensitive Data Redacted ***"
    if "key_prefix" in value:
        out["key_prefix"] = "*** Sensitive Data Redacted ***"
    return out
