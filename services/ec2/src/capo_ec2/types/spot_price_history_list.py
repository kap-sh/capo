"""Generated from Smithy shape ``com.amazonaws.ec2#SpotPriceHistoryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.spot_price

SpotPriceHistoryList: TypeAlias = list["capo_ec2.types.spot_price.SpotPrice"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SpotPriceHistoryList:
    import capo_ec2.types.spot_price

    out: SpotPriceHistoryList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.spot_price._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> SpotPriceHistoryList:
    import capo_ec2.types.spot_price

    out: SpotPriceHistoryList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.spot_price._deserialize_ec2_query(child))
    return out
