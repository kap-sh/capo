"""Generated from Smithy shape ``com.amazonaws.continuum#TargetDomainSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.target_domain_summary

TargetDomainSummaryList: TypeAlias = list[
    "capo_continuum.types.target_domain_summary.TargetDomainSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> TargetDomainSummaryList:
    import capo_continuum.types.target_domain_summary

    out: TargetDomainSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_continuum.types.target_domain_summary.deserialize_json(item))
    return out
