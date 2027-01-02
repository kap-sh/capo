"""Generated from Smithy shape ``com.amazonaws.ec2#VpnTunnelBandwidth``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VpnTunnelBandwidth: TypeAlias = Literal[
    "standard",
    "large",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: VpnTunnelBandwidth) -> str:
    return value


def _from_ec2_query_text(text: str) -> VpnTunnelBandwidth:
    return cast(VpnTunnelBandwidth, text)


def _serialize_ec2_query(
    value: VpnTunnelBandwidth, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> VpnTunnelBandwidth:
    return _from_ec2_query_text(el.text or "")
