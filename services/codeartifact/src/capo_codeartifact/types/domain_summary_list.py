"""Generated from Smithy shape ``com.amazonaws.codeartifact#DomainSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeartifact.types.domain_summary

DomainSummaryList: TypeAlias = list[
    "capo_codeartifact.types.domain_summary.DomainSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> DomainSummaryList:
    import capo_codeartifact.types.domain_summary

    out: DomainSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codeartifact.types.domain_summary.deserialize_json(item))
    return out
