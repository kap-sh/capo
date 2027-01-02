"""Generated from Smithy shape ``com.amazonaws.securityagent#TargetDomainSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.target_domain_summary

TargetDomainSummaryList: TypeAlias = list[
    "capo_securityagent.types.target_domain_summary.TargetDomainSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TargetDomainSummaryList:
    import capo_securityagent.types.target_domain_summary

    out: TargetDomainSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityagent.types.target_domain_summary._deserialize_json(item)
        )
    return out
