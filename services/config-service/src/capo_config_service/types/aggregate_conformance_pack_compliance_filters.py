"""Generated from Smithy shape ``com.amazonaws.configservice#AggregateConformancePackComplianceFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.account_id
    import capo_config_service.types.aws_region
    import capo_config_service.types.conformance_pack_compliance_type
    import capo_config_service.types.conformance_pack_name


class AggregateConformancePackComplianceFilters(TypedDict, closed=True):
    conformance_pack_name: NotRequired[
        "capo_config_service.types.conformance_pack_name.ConformancePackName"
    ]
    """<p>The name of the conformance pack.</p>"""
    compliance_type: NotRequired[
        "capo_config_service.types.conformance_pack_compliance_type.ConformancePackComplianceType"
    ]
    """<p>The compliance status of the conformance pack.</p>"""
    account_id: NotRequired["capo_config_service.types.account_id.AccountId"]
    """<p>The 12-digit Amazon Web Services account ID of the source account.</p>"""
    aws_region: NotRequired["capo_config_service.types.aws_region.AwsRegion"]
    """<p>The source Amazon Web Services Region from where the data is aggregated.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AggregateConformancePackComplianceFilters) -> dict:
    out: dict = {}
    if "conformance_pack_name" in value:
        out["ConformancePackName"] = value["conformance_pack_name"]
    if "compliance_type" in value:
        import capo_config_service.types.conformance_pack_compliance_type

        out["ComplianceType"] = (
            capo_config_service.types.conformance_pack_compliance_type._serialize_aws_json_1_1(
                value["compliance_type"]
            )
        )
    if "account_id" in value:
        out["AccountId"] = value["account_id"]
    if "aws_region" in value:
        out["AwsRegion"] = value["aws_region"]
    return out
