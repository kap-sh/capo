"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeConfigRuleEvaluationStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.config_rule_evaluation_status_list
    import capo_config_service.types.string


class DescribeConfigRuleEvaluationStatusResponse(TypedDict, closed=True):
    config_rules_evaluation_status: NotRequired[
        "capo_config_service.types.config_rule_evaluation_status_list.ConfigRuleEvaluationStatusList"
    ]
    """<p>Status information about your Config managed rules.</p>"""
    next_token: NotRequired["capo_config_service.types.string.String"]
    """<p>The string that you use in a subsequent request to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeConfigRuleEvaluationStatusResponse:
    out: DescribeConfigRuleEvaluationStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConfigRulesEvaluationStatus") is not None:
        import capo_config_service.types.config_rule_evaluation_status_list

        out["config_rules_evaluation_status"] = (
            capo_config_service.types.config_rule_evaluation_status_list._deserialize_aws_json_1_1(
                data["ConfigRulesEvaluationStatus"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
