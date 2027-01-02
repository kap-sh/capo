"""Generated from Smithy shape ``com.amazonaws.ec2#AdditionalKeyExchangesList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.vpn_additional_key_exchange

AdditionalKeyExchangesList: TypeAlias = list[
    "capo_ec2.types.vpn_additional_key_exchange.VpnAdditionalKeyExchange"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AdditionalKeyExchangesList:
    import capo_ec2.types.vpn_additional_key_exchange

    out: AdditionalKeyExchangesList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.vpn_additional_key_exchange._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> AdditionalKeyExchangesList:
    import capo_ec2.types.vpn_additional_key_exchange

    out: AdditionalKeyExchangesList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.vpn_additional_key_exchange._deserialize_ec2_query(child)
        )
    return out
