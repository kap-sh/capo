"""Generated from Smithy shape ``com.amazonaws.connecthealth#DomainSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connecthealth.types.domain_summary

DomainSummaryList: TypeAlias = list[
    "capo_connecthealth.types.domain_summary.DomainSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DomainSummaryList:
    import capo_connecthealth.types.domain_summary

    out: DomainSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connecthealth.types.domain_summary._deserialize_json(item))
    return out
