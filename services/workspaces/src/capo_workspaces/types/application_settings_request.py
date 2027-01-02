"""Generated from Smithy shape ``com.amazonaws.workspaces#ApplicationSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.application_settings_status_enum
    import capo_workspaces.types.settings_group


class ApplicationSettingsRequest(TypedDict, closed=True):
    status: "capo_workspaces.types.application_settings_status_enum.ApplicationSettingsStatusEnum"
    """<p>Enables or disables persistent application settings for users during their pool sessions.</p>"""
    settings_group: NotRequired["capo_workspaces.types.settings_group.SettingsGroup"]
    """<p>The path prefix for the S3 bucket where users’ persistent application settings are stored. You can allow the same persistent application settings to be used across multiple pools by specifying the same settings group for each pool.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ApplicationSettingsRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.application_settings_status_enum

    out["Status"] = (
        capo_workspaces.types.application_settings_status_enum._serialize_aws_json_1_1(
            value["status"]
        )
    )
    if "settings_group" in value:
        out["SettingsGroup"] = value["settings_group"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ApplicationSettingsRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.application_settings_status_enum

    out["Status"] = (
        capo_workspaces.types.application_settings_status_enum._serialize_cbor(
            value["status"]
        )
    )
    if "settings_group" in value:
        out["SettingsGroup"] = value["settings_group"]
    return out
