"""Generated from Smithy shape ``com.amazonaws.ec2#VpnTunnelOptionsSpecificationsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.vpn_tunnel_options_specification

VpnTunnelOptionsSpecificationsList: TypeAlias = list[
    "capo_ec2.types.vpn_tunnel_options_specification.VpnTunnelOptionsSpecification"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VpnTunnelOptionsSpecificationsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.vpn_tunnel_options_specification

        capo_ec2.types.vpn_tunnel_options_specification._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def _redact_sensitive(value: VpnTunnelOptionsSpecificationsList) -> list[Any]:
    import capo_ec2.types.vpn_tunnel_options_specification

    return [
        capo_ec2.types.vpn_tunnel_options_specification._redact_sensitive(item)
        for item in value
    ]
