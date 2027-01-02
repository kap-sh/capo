"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeOrganizationConfigRulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.organization_config_rules
    import capo_config_service.types.string


class DescribeOrganizationConfigRulesResponse(TypedDict, closed=True):
    organization_config_rules: NotRequired[
        "capo_config_service.types.organization_config_rules.OrganizationConfigRules"
    ]
    """<p>Returns a list of <code>OrganizationConfigRule</code> objects.</p>"""
    next_token: NotRequired["capo_config_service.types.string.String"]
    """<p>The <code>nextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeOrganizationConfigRulesResponse:
    out: DescribeOrganizationConfigRulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("OrganizationConfigRules") is not None:
        import capo_config_service.types.organization_config_rules

        out["organization_config_rules"] = (
            capo_config_service.types.organization_config_rules._deserialize_aws_json_1_1(
                data["OrganizationConfigRules"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
