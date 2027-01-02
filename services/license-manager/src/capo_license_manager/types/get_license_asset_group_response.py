"""Generated from Smithy shape ``com.amazonaws.licensemanager#GetLicenseAssetGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_license_manager.errors import DeserializationError

if TYPE_CHECKING:
    import capo_license_manager.types.license_asset_group


class GetLicenseAssetGroupResponse(TypedDict, closed=True):
    license_asset_group: (
        "capo_license_manager.types.license_asset_group.LicenseAssetGroup"
    )
    """<p>License asset group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetLicenseAssetGroupResponse:
    out: GetLicenseAssetGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("LicenseAssetGroup") is not None:
        import capo_license_manager.types.license_asset_group

        out["license_asset_group"] = (
            capo_license_manager.types.license_asset_group._deserialize_aws_json_1_1(
                data["LicenseAssetGroup"]
            )
        )
    else:
        raise DeserializationError(
            "GetLicenseAssetGroupResponse.license_asset_group required"
        )
    return out
