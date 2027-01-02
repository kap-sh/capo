"""Generated from Smithy shape ``com.amazonaws.configservice#AggregateComplianceByConformancePack``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.account_id
    import capo_config_service.types.aggregate_conformance_pack_compliance
    import capo_config_service.types.aws_region
    import capo_config_service.types.conformance_pack_name


class AggregateComplianceByConformancePack(TypedDict, closed=True):
    conformance_pack_name: NotRequired[
        "capo_config_service.types.conformance_pack_name.ConformancePackName"
    ]
    """<p>The name of the conformance pack.</p>"""
    compliance: NotRequired[
        "capo_config_service.types.aggregate_conformance_pack_compliance.AggregateConformancePackCompliance"
    ]
    """<p>The compliance status of the conformance pack.</p>"""
    account_id: NotRequired["capo_config_service.types.account_id.AccountId"]
    """<p>The 12-digit Amazon Web Services account ID of the source account.</p>"""
    aws_region: NotRequired["capo_config_service.types.aws_region.AwsRegion"]
    """<p>The source Amazon Web Services Region from where the data is aggregated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AggregateComplianceByConformancePack:
    out: AggregateComplianceByConformancePack = {}  # type: ignore[typeddict-item]
    if data.get("ConformancePackName") is not None:
        out["conformance_pack_name"] = data["ConformancePackName"]
    if data.get("Compliance") is not None:
        import capo_config_service.types.aggregate_conformance_pack_compliance

        out["compliance"] = (
            capo_config_service.types.aggregate_conformance_pack_compliance._deserialize_aws_json_1_1(
                data["Compliance"]
            )
        )
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("AwsRegion") is not None:
        out["aws_region"] = data["AwsRegion"]
    return out
