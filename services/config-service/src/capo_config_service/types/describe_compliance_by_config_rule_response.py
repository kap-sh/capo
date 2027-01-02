"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeComplianceByConfigRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.compliance_by_config_rules
    import capo_config_service.types.string


class DescribeComplianceByConfigRuleResponse(TypedDict, closed=True):
    compliance_by_config_rules: NotRequired[
        "capo_config_service.types.compliance_by_config_rules.ComplianceByConfigRules"
    ]
    """<p>Indicates whether each of the specified Config rules is compliant.</p>"""
    next_token: NotRequired["capo_config_service.types.string.String"]
    """<p>The string that you use in a subsequent request to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeComplianceByConfigRuleResponse:
    out: DescribeComplianceByConfigRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("ComplianceByConfigRules") is not None:
        import capo_config_service.types.compliance_by_config_rules

        out["compliance_by_config_rules"] = (
            capo_config_service.types.compliance_by_config_rules._deserialize_aws_json_1_1(
                data["ComplianceByConfigRules"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
