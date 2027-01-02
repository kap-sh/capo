"""Generated from Smithy shape ``com.amazonaws.directoryservice#UpdateRadiusRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.directory_id
    import capo_directory_service.types.radius_settings


class UpdateRadiusRequest(TypedDict, closed=True):
    directory_id: "capo_directory_service.types.directory_id.DirectoryId"
    """<p>The identifier of the directory for which to update the RADIUS server information.</p>"""
    radius_settings: "capo_directory_service.types.radius_settings.RadiusSettings"
    """<p>A <a>RadiusSettings</a> object that contains information about the RADIUS server.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateRadiusRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    import capo_directory_service.types.radius_settings

    out["RadiusSettings"] = (
        capo_directory_service.types.radius_settings._serialize_aws_json_1_1(
            value["radius_settings"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateRadiusRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    import capo_directory_service.types.radius_settings

    out["RadiusSettings"] = (
        capo_directory_service.types.radius_settings._serialize_cbor(
            value["radius_settings"]
        )
    )
    return out


def _redact_sensitive(value: UpdateRadiusRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "radius_settings" in value:
        import capo_directory_service.types.radius_settings

        out["radius_settings"] = (
            capo_directory_service.types.radius_settings._redact_sensitive(
                value["radius_settings"]
            )
        )
    return out
