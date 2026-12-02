"""Generated from Smithy shape ``com.amazonaws.ec2#VolumeFailoverInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.volume_failover_info

VolumeFailoverInfoList: TypeAlias = list[
    "capo_ec2.types.volume_failover_info.VolumeFailoverInfo"
]


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: VolumeFailoverInfoList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.volume_failover_info

        capo_ec2.types.volume_failover_info.serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_ec2_query(el: Element) -> VolumeFailoverInfoList:
    import capo_ec2.types.volume_failover_info

    out: VolumeFailoverInfoList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.volume_failover_info.deserialize_ec2_query(child))
    return out


def deserialize_ec2_query_flat(parent: Element, tag: str) -> VolumeFailoverInfoList:
    import capo_ec2.types.volume_failover_info

    out: VolumeFailoverInfoList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.volume_failover_info.deserialize_ec2_query(child))
    return out
