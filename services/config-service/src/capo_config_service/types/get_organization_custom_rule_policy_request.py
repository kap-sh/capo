"""Generated from Smithy shape ``com.amazonaws.configservice#GetOrganizationCustomRulePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.organization_config_rule_name


class GetOrganizationCustomRulePolicyRequest(TypedDict, closed=True):
    organization_config_rule_name: "capo_config_service.types.organization_config_rule_name.OrganizationConfigRuleName"
    """<p>The name of your organization Config Custom Policy rule. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetOrganizationCustomRulePolicyRequest) -> dict:
    out: dict = {}
    out["OrganizationConfigRuleName"] = value["organization_config_rule_name"]
    return out
