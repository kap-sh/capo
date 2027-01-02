"""Generated from Smithy shape ``com.amazonaws.ec2#DevicePostureOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.client_vpn_trust_provider_request_list


class DevicePostureOptions(TypedDict, closed=True):
    trust_providers: NotRequired[
        "capo_ec2.types.client_vpn_trust_provider_request_list.ClientVpnTrustProviderRequestList"
    ]
    """<p>The device trust providers to configure for the Client VPN endpoint.</p>"""
    enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether device posture evaluation is enabled for the Client VPN endpoint. Specify <code>false</code> to disable device posture, which clears the configured device trust providers.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DevicePostureOptions, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "trust_providers" in value:
        import capo_ec2.types.client_vpn_trust_provider_request_list

        capo_ec2.types.client_vpn_trust_provider_request_list._serialize_ec2_query(
            value["trust_providers"], pairs, f"{key_prefix}TrustProvider"
        )
    if "enabled" in value:
        pairs.append((f"{key_prefix}Enabled", "true" if value["enabled"] else "false"))
