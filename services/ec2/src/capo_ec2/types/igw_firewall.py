"""Generated from Smithy shape ``com.amazonaws.ec2#IgwFirewall``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.firewall_arn
    import capo_ec2.types.firewall_onboarding_status


class IgwFirewall(TypedDict, closed=True):
    firewall_arn: NotRequired["capo_ec2.types.firewall_arn.FirewallArn"]
    """<p>The ARN of the firewall that inspects traffic for this route.</p>"""
    status: NotRequired[
        "capo_ec2.types.firewall_onboarding_status.FirewallOnboardingStatus"
    ]
    """<p>The status of the firewall that inspects traffic for this route. Uses the same values as <code>NetworkFirewallAssociation$firewallOnboardingStatus</code>: <code>active</code>, <code>disabling</code>, or <code>pending</code>.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: IgwFirewall, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "firewall_arn" in value:
        pairs.append((f"{key_prefix}FirewallArn", str(value["firewall_arn"])))
    if "status" in value:
        import capo_ec2.types.firewall_onboarding_status

        capo_ec2.types.firewall_onboarding_status.serialize_ec2_query(
            value["status"], pairs, f"{key_prefix}Status"
        )


def deserialize_ec2_query(el: Element) -> IgwFirewall:
    out: IgwFirewall = {}  # type: ignore[typeddict-item]
    child_firewall_arn = el.find("firewallArn")
    if child_firewall_arn is not None:
        out["firewall_arn"] = str(child_firewall_arn.text or "")
    child_status = el.find("status")
    if child_status is not None:
        import capo_ec2.types.firewall_onboarding_status

        out["status"] = capo_ec2.types.firewall_onboarding_status.deserialize_ec2_query(
            child_status
        )
    return out
