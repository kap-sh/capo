"""Generated from Smithy shape ``com.amazonaws.datazone#DomainUnitSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.domain_unit_summary

DomainUnitSummaries: TypeAlias = list[
    "capo_datazone.types.domain_unit_summary.DomainUnitSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DomainUnitSummaries:
    import capo_datazone.types.domain_unit_summary

    out: DomainUnitSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.domain_unit_summary._deserialize_json(item))
    return out
