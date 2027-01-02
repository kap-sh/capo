"""Generated from Smithy shape ``com.amazonaws.ec2#VpnConnectionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.vpn_connection

VpnConnectionList: TypeAlias = list["capo_ec2.types.vpn_connection.VpnConnection"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VpnConnectionList:
    import capo_ec2.types.vpn_connection

    out: VpnConnectionList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.vpn_connection._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> VpnConnectionList:
    import capo_ec2.types.vpn_connection

    out: VpnConnectionList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.vpn_connection._deserialize_ec2_query(child))
    return out


def _redact_sensitive(value: VpnConnectionList) -> list[Any]:
    import capo_ec2.types.vpn_connection

    return [capo_ec2.types.vpn_connection._redact_sensitive(item) for item in value]
