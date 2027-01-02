"""Generated from Smithy shape ``com.amazonaws.dataexchange#RequestDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.create_s3_data_access_from_s3_bucket_request_details
    import capo_dataexchange.types.export_asset_to_signed_url_request_details
    import capo_dataexchange.types.export_assets_to_s3_request_details
    import capo_dataexchange.types.export_revisions_to_s3_request_details
    import capo_dataexchange.types.import_asset_from_api_gateway_api_request_details
    import capo_dataexchange.types.import_asset_from_signed_url_request_details
    import capo_dataexchange.types.import_assets_from_lake_formation_tag_policy_request_details
    import capo_dataexchange.types.import_assets_from_redshift_data_shares_request_details
    import capo_dataexchange.types.import_assets_from_s3_request_details


class RequestDetails(TypedDict, closed=True):
    export_asset_to_signed_url: NotRequired[
        "capo_dataexchange.types.export_asset_to_signed_url_request_details.ExportAssetToSignedUrlRequestDetails"
    ]
    """<p>Details about the export to signed URL request.</p>"""
    export_assets_to_s3: NotRequired[
        "capo_dataexchange.types.export_assets_to_s3_request_details.ExportAssetsToS3RequestDetails"
    ]
    """<p>Details about the export to Amazon S3 request.</p>"""
    export_revisions_to_s3: NotRequired[
        "capo_dataexchange.types.export_revisions_to_s3_request_details.ExportRevisionsToS3RequestDetails"
    ]
    """<p>Details about the export to Amazon S3 request.</p>"""
    import_asset_from_signed_url: NotRequired[
        "capo_dataexchange.types.import_asset_from_signed_url_request_details.ImportAssetFromSignedUrlRequestDetails"
    ]
    """<p>Details about the import from Amazon S3 request.</p>"""
    import_assets_from_s3: NotRequired[
        "capo_dataexchange.types.import_assets_from_s3_request_details.ImportAssetsFromS3RequestDetails"
    ]
    """<p>Details about the import asset from API Gateway API request.</p>"""
    import_assets_from_redshift_data_shares: NotRequired[
        "capo_dataexchange.types.import_assets_from_redshift_data_shares_request_details.ImportAssetsFromRedshiftDataSharesRequestDetails"
    ]
    """<p>Details from an import from Amazon Redshift datashare request.</p>"""
    import_asset_from_api_gateway_api: NotRequired[
        "capo_dataexchange.types.import_asset_from_api_gateway_api_request_details.ImportAssetFromApiGatewayApiRequestDetails"
    ]
    """<p>Details about the import from signed URL request.</p>"""
    create_s3_data_access_from_s3_bucket: NotRequired[
        "capo_dataexchange.types.create_s3_data_access_from_s3_bucket_request_details.CreateS3DataAccessFromS3BucketRequestDetails"
    ]
    """<p>Details of the request to create S3 data access from the Amazon S3 bucket.</p>"""
    import_assets_from_lake_formation_tag_policy: NotRequired[
        "capo_dataexchange.types.import_assets_from_lake_formation_tag_policy_request_details.ImportAssetsFromLakeFormationTagPolicyRequestDetails"
    ]
    """<p>Request details for the ImportAssetsFromLakeFormationTagPolicy job.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RequestDetails) -> dict:
    out: dict = {}
    if "export_asset_to_signed_url" in value:
        import capo_dataexchange.types.export_asset_to_signed_url_request_details

        out["ExportAssetToSignedUrl"] = (
            capo_dataexchange.types.export_asset_to_signed_url_request_details._serialize_json(
                value["export_asset_to_signed_url"]
            )
        )
    if "export_assets_to_s3" in value:
        import capo_dataexchange.types.export_assets_to_s3_request_details

        out["ExportAssetsToS3"] = (
            capo_dataexchange.types.export_assets_to_s3_request_details._serialize_json(
                value["export_assets_to_s3"]
            )
        )
    if "export_revisions_to_s3" in value:
        import capo_dataexchange.types.export_revisions_to_s3_request_details

        out["ExportRevisionsToS3"] = (
            capo_dataexchange.types.export_revisions_to_s3_request_details._serialize_json(
                value["export_revisions_to_s3"]
            )
        )
    if "import_asset_from_signed_url" in value:
        import capo_dataexchange.types.import_asset_from_signed_url_request_details

        out["ImportAssetFromSignedUrl"] = (
            capo_dataexchange.types.import_asset_from_signed_url_request_details._serialize_json(
                value["import_asset_from_signed_url"]
            )
        )
    if "import_assets_from_s3" in value:
        import capo_dataexchange.types.import_assets_from_s3_request_details

        out["ImportAssetsFromS3"] = (
            capo_dataexchange.types.import_assets_from_s3_request_details._serialize_json(
                value["import_assets_from_s3"]
            )
        )
    if "import_assets_from_redshift_data_shares" in value:
        import capo_dataexchange.types.import_assets_from_redshift_data_shares_request_details

        out["ImportAssetsFromRedshiftDataShares"] = (
            capo_dataexchange.types.import_assets_from_redshift_data_shares_request_details._serialize_json(
                value["import_assets_from_redshift_data_shares"]
            )
        )
    if "import_asset_from_api_gateway_api" in value:
        import capo_dataexchange.types.import_asset_from_api_gateway_api_request_details

        out["ImportAssetFromApiGatewayApi"] = (
            capo_dataexchange.types.import_asset_from_api_gateway_api_request_details._serialize_json(
                value["import_asset_from_api_gateway_api"]
            )
        )
    if "create_s3_data_access_from_s3_bucket" in value:
        import capo_dataexchange.types.create_s3_data_access_from_s3_bucket_request_details

        out["CreateS3DataAccessFromS3Bucket"] = (
            capo_dataexchange.types.create_s3_data_access_from_s3_bucket_request_details._serialize_json(
                value["create_s3_data_access_from_s3_bucket"]
            )
        )
    if "import_assets_from_lake_formation_tag_policy" in value:
        import capo_dataexchange.types.import_assets_from_lake_formation_tag_policy_request_details

        out["ImportAssetsFromLakeFormationTagPolicy"] = (
            capo_dataexchange.types.import_assets_from_lake_formation_tag_policy_request_details._serialize_json(
                value["import_assets_from_lake_formation_tag_policy"]
            )
        )
    return out
