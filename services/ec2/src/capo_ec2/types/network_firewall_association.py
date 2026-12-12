"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkFirewallAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.firewall_arn
    import capo_ec2.types.firewall_mode
    import capo_ec2.types.firewall_onboarding_status


class NetworkFirewallAssociation(TypedDict, closed=True):
    firewall_arn: NotRequired["capo_ec2.types.firewall_arn.FirewallArn"]
    """<p>The Amazon Resource Name (ARN) of the firewall.</p>"""
    firewall_onboarding_status: NotRequired[
        "capo_ec2.types.firewall_onboarding_status.FirewallOnboardingStatus"
    ]
    """<p>The status of the firewall for the VPC. Possible values:</p> <ul> <li> <p> <code>active</code>: The firewall inspects traffic for the VPC.</p> </li> <li> <p> <code>disabling</code>: Amazon Web Services is removing the firewall from the VPC.</p> </li> <li> <p> <code>pending</code>: Amazon Web Services is setting up the firewall for the VPC. The firewall might not inspect traffic yet.</p> </li> </ul>"""
    firewall_mode: NotRequired["capo_ec2.types.firewall_mode.FirewallMode"]
    """<p>The mode of the firewall. Possible values:</p> <ul> <li> <p> <code>enforce</code>: The firewall applies its policy to traffic.</p> </li> <li> <p> <code>monitor</code>: The firewall logs traffic that its policy would act on, but doesn't block it.</p> </li> </ul>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: NetworkFirewallAssociation, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "firewall_arn" in value:
        pairs.append((f"{key_prefix}FirewallArn", str(value["firewall_arn"])))
    if "firewall_onboarding_status" in value:
        import capo_ec2.types.firewall_onboarding_status

        capo_ec2.types.firewall_onboarding_status.serialize_ec2_query(
            value["firewall_onboarding_status"],
            pairs,
            f"{key_prefix}FirewallOnboardingStatus",
        )
    if "firewall_mode" in value:
        import capo_ec2.types.firewall_mode

        capo_ec2.types.firewall_mode.serialize_ec2_query(
            value["firewall_mode"], pairs, f"{key_prefix}FirewallMode"
        )


def deserialize_ec2_query(el: Element) -> NetworkFirewallAssociation:
    out: NetworkFirewallAssociation = {}  # type: ignore[typeddict-item]
    child_firewall_arn = el.find("firewallArn")
    if child_firewall_arn is not None:
        out["firewall_arn"] = str(child_firewall_arn.text or "")
    child_firewall_onboarding_status = el.find("firewallOnboardingStatus")
    if child_firewall_onboarding_status is not None:
        import capo_ec2.types.firewall_onboarding_status

        out["firewall_onboarding_status"] = (
            capo_ec2.types.firewall_onboarding_status.deserialize_ec2_query(
                child_firewall_onboarding_status
            )
        )
    child_firewall_mode = el.find("firewallMode")
    if child_firewall_mode is not None:
        import capo_ec2.types.firewall_mode

        out["firewall_mode"] = capo_ec2.types.firewall_mode.deserialize_ec2_query(
            child_firewall_mode
        )
    return out
