"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ExportRDSDatabaseRecommendationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.account_ids
    import capo_compute_optimizer.types.exportable_rdsdb_fields
    import capo_compute_optimizer.types.file_format
    import capo_compute_optimizer.types.include_member_accounts
    import capo_compute_optimizer.types.rdsdb_recommendation_filters
    import capo_compute_optimizer.types.recommendation_preferences
    import capo_compute_optimizer.types.s3_destination_config


class ExportRDSDatabaseRecommendationsRequest(TypedDict, closed=True):
    account_ids: NotRequired["capo_compute_optimizer.types.account_ids.AccountIds"]
    """<p> The Amazon Web Services account IDs for the export Amazon Aurora and RDS database recommendations. </p> <p>If your account is the management account or the delegated administrator of an organization, use this parameter to specify the member account you want to export recommendations to.</p> <p>This parameter can't be specified together with the include member accounts parameter. The parameters are mutually exclusive.</p> <p>If this parameter or the include member accounts parameter is omitted, the recommendations for member accounts aren't included in the export.</p> <p>You can specify multiple account IDs per request.</p>"""
    filters: NotRequired[
        "capo_compute_optimizer.types.rdsdb_recommendation_filters.RDSDBRecommendationFilters"
    ]
    """<p> An array of objects to specify a filter that exports a more specific set of Amazon Aurora and RDS recommendations. </p>"""
    fields_to_export: NotRequired[
        "capo_compute_optimizer.types.exportable_rdsdb_fields.ExportableRDSDBFields"
    ]
    """<p>The recommendations data to include in the export file. For more information about the fields that can be exported, see <a href="https://docs.aws.amazon.com/compute-optimizer/latest/ug/exporting-recommendations.html#exported-files">Exported files</a> in the <i>Compute Optimizer User Guide</i>.</p>"""
    s3_destination_config: (
        "capo_compute_optimizer.types.s3_destination_config.S3DestinationConfig"
    )
    file_format: NotRequired["capo_compute_optimizer.types.file_format.FileFormat"]
    """<p> The format of the export file. </p> <p>The CSV file is the only export file format currently supported.</p>"""
    include_member_accounts: NotRequired[
        "capo_compute_optimizer.types.include_member_accounts.IncludeMemberAccounts"
    ]
    """<p>If your account is the management account or the delegated administrator of an organization, this parameter indicates whether to include recommendations for resources in all member accounts of the organization.</p> <p>The member accounts must also be opted in to Compute Optimizer, and trusted access for Compute Optimizer must be enabled in the organization account. For more information, see <a href="https://docs.aws.amazon.com/compute-optimizer/latest/ug/security-iam.html#trusted-service-access">Compute Optimizer and Amazon Web Services Organizations trusted access</a> in the <i>Compute Optimizer User Guide</i>.</p> <p>If this parameter is omitted, recommendations for member accounts of the organization aren't included in the export file.</p> <p>If this parameter or the account ID parameter is omitted, recommendations for member accounts aren't included in the export.</p>"""
    recommendation_preferences: NotRequired[
        "capo_compute_optimizer.types.recommendation_preferences.RecommendationPreferences"
    ]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ExportRDSDatabaseRecommendationsRequest) -> dict:
    out: dict = {}
    if "account_ids" in value:
        import capo_compute_optimizer.types.account_ids

        out["accountIds"] = (
            capo_compute_optimizer.types.account_ids._serialize_aws_json_1_0(
                value["account_ids"]
            )
        )
    if "filters" in value:
        import capo_compute_optimizer.types.rdsdb_recommendation_filters

        out["filters"] = (
            capo_compute_optimizer.types.rdsdb_recommendation_filters._serialize_aws_json_1_0(
                value["filters"]
            )
        )
    if "fields_to_export" in value:
        import capo_compute_optimizer.types.exportable_rdsdb_fields

        out["fieldsToExport"] = (
            capo_compute_optimizer.types.exportable_rdsdb_fields._serialize_aws_json_1_0(
                value["fields_to_export"]
            )
        )
    import capo_compute_optimizer.types.s3_destination_config

    out["s3DestinationConfig"] = (
        capo_compute_optimizer.types.s3_destination_config._serialize_aws_json_1_0(
            value["s3_destination_config"]
        )
    )
    if "file_format" in value:
        import capo_compute_optimizer.types.file_format

        out["fileFormat"] = (
            capo_compute_optimizer.types.file_format._serialize_aws_json_1_0(
                value["file_format"]
            )
        )
    if "include_member_accounts" in value:
        out["includeMemberAccounts"] = value["include_member_accounts"]
    if "recommendation_preferences" in value:
        import capo_compute_optimizer.types.recommendation_preferences

        out["recommendationPreferences"] = (
            capo_compute_optimizer.types.recommendation_preferences._serialize_aws_json_1_0(
                value["recommendation_preferences"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExportRDSDatabaseRecommendationsRequest) -> dict:
    out: dict = {}
    if "account_ids" in value:
        import capo_compute_optimizer.types.account_ids

        out["accountIds"] = capo_compute_optimizer.types.account_ids._serialize_cbor(
            value["account_ids"]
        )
    if "filters" in value:
        import capo_compute_optimizer.types.rdsdb_recommendation_filters

        out["filters"] = (
            capo_compute_optimizer.types.rdsdb_recommendation_filters._serialize_cbor(
                value["filters"]
            )
        )
    if "fields_to_export" in value:
        import capo_compute_optimizer.types.exportable_rdsdb_fields

        out["fieldsToExport"] = (
            capo_compute_optimizer.types.exportable_rdsdb_fields._serialize_cbor(
                value["fields_to_export"]
            )
        )
    import capo_compute_optimizer.types.s3_destination_config

    out["s3DestinationConfig"] = (
        capo_compute_optimizer.types.s3_destination_config._serialize_cbor(
            value["s3_destination_config"]
        )
    )
    if "file_format" in value:
        import capo_compute_optimizer.types.file_format

        out["fileFormat"] = capo_compute_optimizer.types.file_format._serialize_cbor(
            value["file_format"]
        )
    if "include_member_accounts" in value:
        out["includeMemberAccounts"] = value["include_member_accounts"]
    if "recommendation_preferences" in value:
        import capo_compute_optimizer.types.recommendation_preferences

        out["recommendationPreferences"] = (
            capo_compute_optimizer.types.recommendation_preferences._serialize_cbor(
                value["recommendation_preferences"]
            )
        )
    return out
