"""Generated from Smithy shape ``com.amazonaws.licensemanager#DeleteLicenseAssetGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.license_asset_group_status


class DeleteLicenseAssetGroupResponse(TypedDict, closed=True):
    status: (
        "capo_license_manager.types.license_asset_group_status.LicenseAssetGroupStatus"
    )
    """<p>License asset group status.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteLicenseAssetGroupResponse:
    out: DeleteLicenseAssetGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_license_manager.types.license_asset_group_status

        out["status"] = (
            capo_license_manager.types.license_asset_group_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_license_manager.types.license_asset_group_status.LicenseAssetGroupStatus",
            "",
        )
    return out
