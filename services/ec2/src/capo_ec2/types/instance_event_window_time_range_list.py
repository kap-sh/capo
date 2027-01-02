"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceEventWindowTimeRangeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_event_window_time_range

InstanceEventWindowTimeRangeList: TypeAlias = list[
    "capo_ec2.types.instance_event_window_time_range.InstanceEventWindowTimeRange"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceEventWindowTimeRangeList:
    import capo_ec2.types.instance_event_window_time_range

    out: InstanceEventWindowTimeRangeList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.instance_event_window_time_range._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> InstanceEventWindowTimeRangeList:
    import capo_ec2.types.instance_event_window_time_range

    out: InstanceEventWindowTimeRangeList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.instance_event_window_time_range._deserialize_ec2_query(
                child
            )
        )
    return out
