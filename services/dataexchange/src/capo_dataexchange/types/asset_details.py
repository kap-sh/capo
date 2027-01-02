"""Generated from Smithy shape ``com.amazonaws.dataexchange#AssetDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.api_gateway_api_asset
    import capo_dataexchange.types.lake_formation_data_permission_asset
    import capo_dataexchange.types.redshift_data_share_asset
    import capo_dataexchange.types.s3_data_access_asset
    import capo_dataexchange.types.s3_snapshot_asset


class AssetDetails(TypedDict, closed=True):
    s3_snapshot_asset: NotRequired[
        "capo_dataexchange.types.s3_snapshot_asset.S3SnapshotAsset"
    ]
    """<p>The Amazon S3 object that is the asset.</p>"""
    redshift_data_share_asset: NotRequired[
        "capo_dataexchange.types.redshift_data_share_asset.RedshiftDataShareAsset"
    ]
    """<p>The Amazon Redshift datashare that is the asset.</p>"""
    api_gateway_api_asset: NotRequired[
        "capo_dataexchange.types.api_gateway_api_asset.ApiGatewayApiAsset"
    ]
    """<p>Information about the API Gateway API asset.</p>"""
    s3_data_access_asset: NotRequired[
        "capo_dataexchange.types.s3_data_access_asset.S3DataAccessAsset"
    ]
    """<p>The Amazon S3 data access that is the asset.</p>"""
    lake_formation_data_permission_asset: NotRequired[
        "capo_dataexchange.types.lake_formation_data_permission_asset.LakeFormationDataPermissionAsset"
    ]
    """<p>The AWS Lake Formation data permission that is the asset.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssetDetails:
    out: AssetDetails = {}  # type: ignore[typeddict-item]
    if data.get("S3SnapshotAsset") is not None:
        import capo_dataexchange.types.s3_snapshot_asset

        out["s3_snapshot_asset"] = (
            capo_dataexchange.types.s3_snapshot_asset._deserialize_json(
                data["S3SnapshotAsset"]
            )
        )
    if data.get("RedshiftDataShareAsset") is not None:
        import capo_dataexchange.types.redshift_data_share_asset

        out["redshift_data_share_asset"] = (
            capo_dataexchange.types.redshift_data_share_asset._deserialize_json(
                data["RedshiftDataShareAsset"]
            )
        )
    if data.get("ApiGatewayApiAsset") is not None:
        import capo_dataexchange.types.api_gateway_api_asset

        out["api_gateway_api_asset"] = (
            capo_dataexchange.types.api_gateway_api_asset._deserialize_json(
                data["ApiGatewayApiAsset"]
            )
        )
    if data.get("S3DataAccessAsset") is not None:
        import capo_dataexchange.types.s3_data_access_asset

        out["s3_data_access_asset"] = (
            capo_dataexchange.types.s3_data_access_asset._deserialize_json(
                data["S3DataAccessAsset"]
            )
        )
    if data.get("LakeFormationDataPermissionAsset") is not None:
        import capo_dataexchange.types.lake_formation_data_permission_asset

        out["lake_formation_data_permission_asset"] = (
            capo_dataexchange.types.lake_formation_data_permission_asset._deserialize_json(
                data["LakeFormationDataPermissionAsset"]
            )
        )
    return out
