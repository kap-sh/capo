"""Generated from Smithy shape ``com.amazonaws.resiliencehub#ResiliencyPolicies``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.resiliency_policy

ResiliencyPolicies: TypeAlias = list[
    "capo_resiliencehub.types.resiliency_policy.ResiliencyPolicy"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResiliencyPolicies:
    import capo_resiliencehub.types.resiliency_policy

    out: ResiliencyPolicies = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehub.types.resiliency_policy._deserialize_json(item))
    return out


def _redact_sensitive(value: ResiliencyPolicies) -> list[Any]:
    import capo_resiliencehub.types.resiliency_policy

    return [
        capo_resiliencehub.types.resiliency_policy._redact_sensitive(item)
        for item in value
    ]
