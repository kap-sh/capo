"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsNetworkFirewallFirewallPolicyDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.firewall_policy_details
    import capo_securityhub.types.non_empty_string


class AwsNetworkFirewallFirewallPolicyDetails(TypedDict, closed=True):
    firewall_policy: NotRequired[
        "capo_securityhub.types.firewall_policy_details.FirewallPolicyDetails"
    ]
    """<p>The firewall policy configuration.</p>"""
    firewall_policy_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ARN of the firewall policy.</p>"""
    firewall_policy_id: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The identifier of the firewall policy.</p>"""
    firewall_policy_name: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The name of the firewall policy.</p>"""
    description: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A description of the firewall policy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsNetworkFirewallFirewallPolicyDetails) -> dict:
    out: dict = {}
    if "firewall_policy" in value:
        import capo_securityhub.types.firewall_policy_details

        out["FirewallPolicy"] = (
            capo_securityhub.types.firewall_policy_details._serialize_json(
                value["firewall_policy"]
            )
        )
    if "firewall_policy_arn" in value:
        out["FirewallPolicyArn"] = value["firewall_policy_arn"]
    if "firewall_policy_id" in value:
        out["FirewallPolicyId"] = value["firewall_policy_id"]
    if "firewall_policy_name" in value:
        out["FirewallPolicyName"] = value["firewall_policy_name"]
    if "description" in value:
        out["Description"] = value["description"]
    return out


def _deserialize_json(data: dict) -> AwsNetworkFirewallFirewallPolicyDetails:
    out: AwsNetworkFirewallFirewallPolicyDetails = {}  # type: ignore[typeddict-item]
    if data.get("FirewallPolicy") is not None:
        import capo_securityhub.types.firewall_policy_details

        out["firewall_policy"] = (
            capo_securityhub.types.firewall_policy_details._deserialize_json(
                data["FirewallPolicy"]
            )
        )
    if data.get("FirewallPolicyArn") is not None:
        out["firewall_policy_arn"] = data["FirewallPolicyArn"]
    if data.get("FirewallPolicyId") is not None:
        out["firewall_policy_id"] = data["FirewallPolicyId"]
    if data.get("FirewallPolicyName") is not None:
        out["firewall_policy_name"] = data["FirewallPolicyName"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
