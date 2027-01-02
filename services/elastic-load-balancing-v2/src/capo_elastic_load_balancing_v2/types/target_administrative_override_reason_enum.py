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
def _from_query_text(text: str) -> TargetAdministrativeOverrideReasonEnum:
    return cast(TargetAdministrativeOverrideReasonEnum, text)


def _deserialize_query(el: Element) -> TargetAdministrativeOverrideReasonEnum:
    return _from_query_text(el.text or "")
