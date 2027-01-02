"""Generated from Smithy shape ``com.amazonaws.configservice#GetOrganizationConfigRuleDetailedStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.organization_config_rule_detailed_status
    import capo_config_service.types.string


class GetOrganizationConfigRuleDetailedStatusResponse(TypedDict, closed=True):
    organization_config_rule_detailed_status: NotRequired[
        "capo_config_service.types.organization_config_rule_detailed_status.OrganizationConfigRuleDetailedStatus"
    ]
    """<p>A list of <code>MemberAccountStatus</code> objects.</p>"""
    next_token: NotRequired["capo_config_service.types.string.String"]
    """<p>The <code>nextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> GetOrganizationConfigRuleDetailedStatusResponse:
    out: GetOrganizationConfigRuleDetailedStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("OrganizationConfigRuleDetailedStatus") is not None:
        import capo_config_service.types.organization_config_rule_detailed_status

        out["organization_config_rule_detailed_status"] = (
            capo_config_service.types.organization_config_rule_detailed_status._deserialize_aws_json_1_1(
                data["OrganizationConfigRuleDetailedStatus"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
