"""Generated from Smithy shape ``com.amazonaws.licensemanager#ListLicenseAssetGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.license_asset_group_list
    import capo_license_manager.types.string


class ListLicenseAssetGroupsResponse(TypedDict, closed=True):
    license_asset_groups: NotRequired[
        "capo_license_manager.types.license_asset_group_list.LicenseAssetGroupList"
    ]
    """<p>License asset groups.</p>"""
    next_token: NotRequired["capo_license_manager.types.string.String"]
    """<p>Token for the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListLicenseAssetGroupsResponse:
    out: ListLicenseAssetGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("LicenseAssetGroups") is not None:
        import capo_license_manager.types.license_asset_group_list

        out["license_asset_groups"] = (
            capo_license_manager.types.license_asset_group_list._deserialize_aws_json_1_1(
                data["LicenseAssetGroups"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
