"""Generated from Smithy shape ``com.amazonaws.licensemanager#ListAssetsForLicenseAssetGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.asset_list
    import capo_license_manager.types.string


class ListAssetsForLicenseAssetGroupResponse(TypedDict, closed=True):
    assets: NotRequired["capo_license_manager.types.asset_list.AssetList"]
    """<p>Assets.</p>"""
    next_token: NotRequired["capo_license_manager.types.string.String"]
    """<p>Token for the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAssetsForLicenseAssetGroupResponse:
    out: ListAssetsForLicenseAssetGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("Assets") is not None:
        import capo_license_manager.types.asset_list

        out["assets"] = capo_license_manager.types.asset_list._deserialize_aws_json_1_1(
            data["Assets"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
