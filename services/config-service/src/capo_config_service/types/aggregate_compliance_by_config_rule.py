"""Generated from Smithy shape ``com.amazonaws.configservice#AggregateComplianceByConfigRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.account_id
    import capo_config_service.types.aws_region
    import capo_config_service.types.compliance
    import capo_config_service.types.config_rule_name


class AggregateComplianceByConfigRule(TypedDict, closed=True):
    config_rule_name: NotRequired[
        "capo_config_service.types.config_rule_name.ConfigRuleName"
    ]
    """<p>The name of the Config rule.</p>"""
    compliance: NotRequired["capo_config_service.types.compliance.Compliance"]
    """<p>Indicates whether an Amazon Web Services resource or Config rule is compliant and provides the number of contributors that affect the compliance.</p>"""
    account_id: NotRequired["capo_config_service.types.account_id.AccountId"]
    """<p>The 12-digit account ID of the source account.</p>"""
    aws_region: NotRequired["capo_config_service.types.aws_region.AwsRegion"]
    """<p>The source region from where the data is aggregated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AggregateComplianceByConfigRule:
    out: AggregateComplianceByConfigRule = {}  # type: ignore[typeddict-item]
    if data.get("ConfigRuleName") is not None:
        out["config_rule_name"] = data["ConfigRuleName"]
    if data.get("Compliance") is not None:
        import capo_config_service.types.compliance

        out["compliance"] = (
            capo_config_service.types.compliance._deserialize_aws_json_1_1(
                data["Compliance"]
            )
        )
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("AwsRegion") is not None:
        out["aws_region"] = data["AwsRegion"]
    return out
