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
def _from_query_text(text: str) -> TargetHealthStateEnum:
    return cast(TargetHealthStateEnum, text)


def _deserialize_query(el: Element) -> TargetHealthStateEnum:
    return _from_query_text(el.text or "")
