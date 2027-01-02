"""Generated from Smithy shape ``com.amazonaws.configservice#OrganizationConformancePack``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.conformance_pack_input_parameters
    import capo_config_service.types.date
    import capo_config_service.types.delivery_s3_bucket
    import capo_config_service.types.delivery_s3_key_prefix
    import capo_config_service.types.excluded_accounts
    import capo_config_service.types.organization_conformance_pack_name
    import capo_config_service.types.string_with_char_limit256


class OrganizationConformancePack(TypedDict, closed=True):
    organization_conformance_pack_name: "capo_config_service.types.organization_conformance_pack_name.OrganizationConformancePackName"
    """<p>The name you assign to an organization conformance pack.</p>"""
    organization_conformance_pack_arn: (
        "capo_config_service.types.string_with_char_limit256.StringWithCharLimit256"
    )
    """<p>Amazon Resource Name (ARN) of organization conformance pack.</p>"""
    delivery_s3_bucket: NotRequired[
        "capo_config_service.types.delivery_s3_bucket.DeliveryS3Bucket"
    ]
    """<p>The name of the Amazon S3 bucket where Config stores conformance pack templates. </p> <note> <p>This field is optional.</p> </note>"""
    delivery_s3_key_prefix: NotRequired[
        "capo_config_service.types.delivery_s3_key_prefix.DeliveryS3KeyPrefix"
    ]
    """<p>Any folder structure you want to add to an Amazon S3 bucket.</p> <note> <p>This field is optional.</p> </note>"""
    conformance_pack_input_parameters: NotRequired[
        "capo_config_service.types.conformance_pack_input_parameters.ConformancePackInputParameters"
    ]
    """<p>A list of <code>ConformancePackInputParameter</code> objects.</p>"""
    excluded_accounts: NotRequired[
        "capo_config_service.types.excluded_accounts.ExcludedAccounts"
    ]
    """<p>A comma-separated list of accounts excluded from organization conformance pack.</p>"""
    last_update_time: "capo_config_service.types.date.Date"
    """<p>Last time when organization conformation pack was updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OrganizationConformancePack:
    out: OrganizationConformancePack = {}  # type: ignore[typeddict-item]
    if data.get("OrganizationConformancePackName") is not None:
        out["organization_conformance_pack_name"] = data[
            "OrganizationConformancePackName"
        ]
    else:
        out["organization_conformance_pack_name"] = ""
    if data.get("OrganizationConformancePackArn") is not None:
        out["organization_conformance_pack_arn"] = data[
            "OrganizationConformancePackArn"
        ]
    else:
        out["organization_conformance_pack_arn"] = ""
    if data.get("DeliveryS3Bucket") is not None:
        out["delivery_s3_bucket"] = data["DeliveryS3Bucket"]
    if data.get("DeliveryS3KeyPrefix") is not None:
        out["delivery_s3_key_prefix"] = data["DeliveryS3KeyPrefix"]
    if data.get("ConformancePackInputParameters") is not None:
        import capo_config_service.types.conformance_pack_input_parameters

        out["conformance_pack_input_parameters"] = (
            capo_config_service.types.conformance_pack_input_parameters._deserialize_aws_json_1_1(
                data["ConformancePackInputParameters"]
            )
        )
    if data.get("ExcludedAccounts") is not None:
        import capo_config_service.types.excluded_accounts

        out["excluded_accounts"] = (
            capo_config_service.types.excluded_accounts._deserialize_aws_json_1_1(
                data["ExcludedAccounts"]
            )
        )
    if data.get("LastUpdateTime") is not None:
        import capo_config_service.types.date

        out["last_update_time"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["LastUpdateTime"]
            )
        )
    else:
        import datetime

        out["last_update_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
