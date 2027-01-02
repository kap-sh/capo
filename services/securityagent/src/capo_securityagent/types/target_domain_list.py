"""Generated from Smithy shape ``com.amazonaws.securityagent#TargetDomainList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.target_domain

TargetDomainList: TypeAlias = list[
    "capo_securityagent.types.target_domain.TargetDomain"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TargetDomainList:
    import capo_securityagent.types.target_domain

    out: TargetDomainList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.target_domain._deserialize_json(item))
    return out
