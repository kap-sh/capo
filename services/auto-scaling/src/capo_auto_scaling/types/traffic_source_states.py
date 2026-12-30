"""Generated from Smithy shape ``com.amazonaws.autoscaling#TrafficSourceStates``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.traffic_source_state

TrafficSourceStates: TypeAlias = list[
    "capo_auto_scaling.types.traffic_source_state.TrafficSourceState"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> TrafficSourceStates:
    import capo_auto_scaling.types.traffic_source_state

    out: TrafficSourceStates = []
    for child in el.findall("member"):
        out.append(
            capo_auto_scaling.types.traffic_source_state.deserialize_query(child)
        )
    return out


def deserialize_query_flat(parent: Element, tag: str) -> TrafficSourceStates:
    import capo_auto_scaling.types.traffic_source_state

    out: TrafficSourceStates = []
    for child in parent.findall(tag):
        out.append(
            capo_auto_scaling.types.traffic_source_state.deserialize_query(child)
        )
    return out
