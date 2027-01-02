"""Generated from Smithy shape ``com.amazonaws.directoryservice#UpdateSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.directory_id
    import capo_directory_service.types.settings


class UpdateSettingsRequest(TypedDict, closed=True):
    directory_id: "capo_directory_service.types.directory_id.DirectoryId"
    """<p>The identifier of the directory for which to update settings.</p>"""
    settings: "capo_directory_service.types.settings.Settings"
    """<p>The list of <a>Setting</a> objects.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateSettingsRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    import capo_directory_service.types.settings

    out["Settings"] = capo_directory_service.types.settings._serialize_aws_json_1_1(
        value["settings"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateSettingsRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    import capo_directory_service.types.settings

    out["Settings"] = capo_directory_service.types.settings._serialize_cbor(
        value["settings"]
    )
    return out
