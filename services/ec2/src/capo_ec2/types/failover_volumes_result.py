"""Generated from Smithy shape ``com.amazonaws.ec2#FailoverVolumesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.volume_failover_info_list


class FailoverVolumesResult(TypedDict, closed=True):
    volume_failovers: NotRequired[
        "capo_ec2.types.volume_failover_info_list.VolumeFailoverInfoList"
    ]
    """<p>The failover details for each volume that was failed over, including its volume ID and the Availability Zones that it failed over from and to.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: FailoverVolumesResult, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "volume_failovers" in value:
        import capo_ec2.types.volume_failover_info_list

        capo_ec2.types.volume_failover_info_list.serialize_ec2_query(
            value["volume_failovers"], pairs, f"{key_prefix}VolumeFailoverSet"
        )


def deserialize_ec2_query(el: Element) -> FailoverVolumesResult:
    out: FailoverVolumesResult = {}  # type: ignore[typeddict-item]
    child_volume_failovers = el.find("volumeFailoverSet")
    if child_volume_failovers is not None:
        import capo_ec2.types.volume_failover_info_list

        out["volume_failovers"] = (
            capo_ec2.types.volume_failover_info_list.deserialize_ec2_query(
                child_volume_failovers
            )
        )
    return out
