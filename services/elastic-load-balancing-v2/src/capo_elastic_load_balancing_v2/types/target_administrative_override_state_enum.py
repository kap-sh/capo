"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#TargetAdministrativeOverrideStateEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

TargetAdministrativeOverrideStateEnum: TypeAlias = Literal[
    "unknown",
    "no_override",
    "zonal_shift_active",
    "zonal_shift_delegated_to_dns",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> TargetAdministrativeOverrideStateEnum:
    return cast(TargetAdministrativeOverrideStateEnum, text)


def _deserialize_query(el: Element) -> TargetAdministrativeOverrideStateEnum:
    return _from_query_text(el.text or "")
