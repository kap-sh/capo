"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#TargetAdministrativeOverrideReasonEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

TargetAdministrativeOverrideReasonEnum: TypeAlias = Literal[
    "AdministrativeOverride.Unknown",
    "AdministrativeOverride.NoOverride",
    "AdministrativeOverride.ZonalShiftActive",
    "AdministrativeOverride.ZonalShiftDelegatedToDns",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> TargetAdministrativeOverrideReasonEnum:
    return cast(TargetAdministrativeOverrideReasonEnum, text)


def deserialize_query(el: Element) -> TargetAdministrativeOverrideReasonEnum:
    return from_query_text(el.text or "")
