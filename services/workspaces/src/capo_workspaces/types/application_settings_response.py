"""Generated from Smithy shape ``com.amazonaws.workspaces#ApplicationSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.application_settings_status_enum
    import capo_workspaces.types.s3_bucket_name
    import capo_workspaces.types.settings_group


class ApplicationSettingsResponse(TypedDict, closed=True):
    status: "capo_workspaces.types.application_settings_status_enum.ApplicationSettingsStatusEnum"
    """<p>Specifies whether persistent application settings are enabled for users during their pool sessions.</p>"""
    settings_group: NotRequired["capo_workspaces.types.settings_group.SettingsGroup"]
    """<p>The path prefix for the S3 bucket where users’ persistent application settings are stored.</p>"""
    s3_bucket_name: NotRequired["capo_workspaces.types.s3_bucket_name.S3BucketName"]
    """<p>The S3 bucket where users’ persistent application settings are stored. When persistent application settings are enabled for the first time for an account in an Amazon Web Services Region, an S3 bucket is created. The bucket is unique to the Amazon Web Services account and the Region.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ApplicationSettingsResponse:
    out: ApplicationSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_workspaces.types.application_settings_status_enum

        out["status"] = (
            capo_workspaces.types.application_settings_status_enum._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_workspaces.types.application_settings_status_enum.ApplicationSettingsStatusEnum",
            "",
        )
    if data.get("SettingsGroup") is not None:
        out["settings_group"] = data["SettingsGroup"]
    if data.get("S3BucketName") is not None:
        out["s3_bucket_name"] = data["S3BucketName"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ApplicationSettingsResponse:
    out: ApplicationSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_workspaces.types.application_settings_status_enum

        out["status"] = (
            capo_workspaces.types.application_settings_status_enum._deserialize_cbor(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_workspaces.types.application_settings_status_enum.ApplicationSettingsStatusEnum",
            "",
        )
    if data.get("SettingsGroup") is not None:
        out["settings_group"] = data["SettingsGroup"]
    if data.get("S3BucketName") is not None:
        out["s3_bucket_name"] = data["S3BucketName"]
    return out
