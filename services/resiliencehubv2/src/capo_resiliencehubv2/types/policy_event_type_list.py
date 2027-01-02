"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#PolicyEventTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.policy_event_type

PolicyEventTypeList: TypeAlias = list[
    "capo_resiliencehubv2.types.policy_event_type.PolicyEventType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PolicyEventTypeList) -> list:
    import capo_resiliencehubv2.types.policy_event_type

    out: list = []
    for item in value:
        out.append(capo_resiliencehubv2.types.policy_event_type._serialize_json(item))
    return out
