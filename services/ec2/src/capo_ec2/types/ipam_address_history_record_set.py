"""Generated from Smithy shape ``com.amazonaws.ec2#IpamAddressHistoryRecordSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_address_history_record

IpamAddressHistoryRecordSet: TypeAlias = list[
    "capo_ec2.types.ipam_address_history_record.IpamAddressHistoryRecord"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> IpamAddressHistoryRecordSet:
    import capo_ec2.types.ipam_address_history_record

    out: IpamAddressHistoryRecordSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.ipam_address_history_record._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> IpamAddressHistoryRecordSet:
    import capo_ec2.types.ipam_address_history_record

    out: IpamAddressHistoryRecordSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.ipam_address_history_record._deserialize_ec2_query(child)
        )
    return out
