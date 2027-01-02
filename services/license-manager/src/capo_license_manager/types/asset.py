"""Generated from Smithy shape ``com.amazonaws.licensemanager#Asset``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.date_time
    import capo_license_manager.types.string


class Asset(TypedDict, closed=True):
    asset_arn: NotRequired["capo_license_manager.types.string.String"]
    """<p>Amazon Resource Name (ARN) of the asset.</p>"""
    latest_asset_discovery_time: NotRequired[
        "capo_license_manager.types.date_time.DateTime"
    ]
    """<p>Latest asset discovery time.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Asset:
    out: Asset = {}  # type: ignore[typeddict-item]
    if data.get("AssetArn") is not None:
        out["asset_arn"] = data["AssetArn"]
    if data.get("LatestAssetDiscoveryTime") is not None:
        import capo_license_manager.types.date_time

        out["latest_asset_discovery_time"] = (
            capo_license_manager.types.date_time._deserialize_aws_json_1_1(
                data["LatestAssetDiscoveryTime"]
            )
        )
    return out
