"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeOrganizationConfigRuleStatusesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.organization_config_rule_statuses
    import capo_config_service.types.string


class DescribeOrganizationConfigRuleStatusesResponse(TypedDict, closed=True):
    organization_config_rule_statuses: NotRequired[
        "capo_config_service.types.organization_config_rule_statuses.OrganizationConfigRuleStatuses"
    ]
    """<p>A list of <code>OrganizationConfigRuleStatus</code> objects.</p>"""
    next_token: NotRequired["capo_config_service.types.string.String"]
    """<p>The <code>nextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeOrganizationConfigRuleStatusesResponse:
    out: DescribeOrganizationConfigRuleStatusesResponse = {}  # type: ignore[typeddict-item]
    if data.get("OrganizationConfigRuleStatuses") is not None:
        import capo_config_service.types.organization_config_rule_statuses

        out["organization_config_rule_statuses"] = (
            capo_config_service.types.organization_config_rule_statuses._deserialize_aws_json_1_1(
                data["OrganizationConfigRuleStatuses"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
