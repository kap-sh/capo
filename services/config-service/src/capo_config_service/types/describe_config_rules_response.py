"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeConfigRulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.config_rules
    import capo_config_service.types.string


class DescribeConfigRulesResponse(TypedDict, closed=True):
    config_rules: NotRequired["capo_config_service.types.config_rules.ConfigRules"]
    """<p>The details about your Config rules.</p>"""
    next_token: NotRequired["capo_config_service.types.string.String"]
    """<p>The string that you use in a subsequent request to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeConfigRulesResponse:
    out: DescribeConfigRulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConfigRules") is not None:
        import capo_config_service.types.config_rules

        out["config_rules"] = (
            capo_config_service.types.config_rules._deserialize_aws_json_1_1(
                data["ConfigRules"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
