"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#CapacityReservationStateEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

CapacityReservationStateEnum: TypeAlias = Literal[
    "provisioned",
    "pending",
    "rebalancing",
    "failed",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> CapacityReservationStateEnum:
    return cast(CapacityReservationStateEnum, text)


def deserialize_query(el: Element) -> CapacityReservationStateEnum:
    return from_query_text(el.text or "")
