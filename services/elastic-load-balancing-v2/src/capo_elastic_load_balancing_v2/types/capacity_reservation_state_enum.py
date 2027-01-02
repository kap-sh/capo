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
def _from_query_text(text: str) -> CapacityReservationStateEnum:
    return cast(CapacityReservationStateEnum, text)


def _deserialize_query(el: Element) -> CapacityReservationStateEnum:
    return _from_query_text(el.text or "")
