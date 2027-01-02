"""Generated from Smithy shape ``com.amazonaws.ssmincidents#ResourcePolicyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_incidents.types.resource_policy

ResourcePolicyList: TypeAlias = list[
    "capo_ssm_incidents.types.resource_policy.ResourcePolicy"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourcePolicyList:
    import capo_ssm_incidents.types.resource_policy

    out: ResourcePolicyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_incidents.types.resource_policy._deserialize_json(item))
    return out
