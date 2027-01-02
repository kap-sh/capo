"""Generated from Smithy shape ``com.amazonaws.networkfirewall#IgwFirewallConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.enforcement_mode


class IgwFirewallConfiguration(TypedDict, closed=True):
    enforcement_mode: "capo_network_firewall.types.enforcement_mode.EnforcementMode"
    """<p>How the internet gateway firewall enforces its rules. The only supported value is <code>POLICY_CONTROLLED</code>, which means that the enforcement mode is set by the firewall policy that Amazon Web Services Network Security Manager associates with the firewall.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: IgwFirewallConfiguration) -> dict:
    out: dict = {}
    import capo_network_firewall.types.enforcement_mode

    out["EnforcementMode"] = (
        capo_network_firewall.types.enforcement_mode._serialize_aws_json_1_0(
            value["enforcement_mode"]
        )
    )
    return out


def _deserialize_aws_json_1_0(data: dict) -> IgwFirewallConfiguration:
    out: IgwFirewallConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("EnforcementMode") is not None:
        import capo_network_firewall.types.enforcement_mode

        out["enforcement_mode"] = (
            capo_network_firewall.types.enforcement_mode._deserialize_aws_json_1_0(
                data["EnforcementMode"]
            )
        )
    else:
        import typing

        out["enforcement_mode"] = typing.cast(
            "capo_network_firewall.types.enforcement_mode.EnforcementMode", ""
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IgwFirewallConfiguration) -> dict:
    out: dict = {}
    import capo_network_firewall.types.enforcement_mode

    out["EnforcementMode"] = (
        capo_network_firewall.types.enforcement_mode._serialize_cbor(
            value["enforcement_mode"]
        )
    )
    return out


def _deserialize_cbor(data: dict) -> IgwFirewallConfiguration:
    out: IgwFirewallConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("EnforcementMode") is not None:
        import capo_network_firewall.types.enforcement_mode

        out["enforcement_mode"] = (
            capo_network_firewall.types.enforcement_mode._deserialize_cbor(
                data["EnforcementMode"]
            )
        )
    else:
        import typing

        out["enforcement_mode"] = typing.cast(
            "capo_network_firewall.types.enforcement_mode.EnforcementMode", ""
        )
    return out
