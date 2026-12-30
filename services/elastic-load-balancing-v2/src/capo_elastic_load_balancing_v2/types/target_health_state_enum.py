"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#TargetHealthStateEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

TargetHealthStateEnum: TypeAlias = Literal[
    "initial",
    "healthy",
    "unhealthy",
    "unhealthy.draining",
    "unused",
    "draining",
    "unavailable",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> TargetHealthStateEnum:
    return cast(TargetHealthStateEnum, text)


def deserialize_query(el: Element) -> TargetHealthStateEnum:
    return from_query_text(el.text or "")
