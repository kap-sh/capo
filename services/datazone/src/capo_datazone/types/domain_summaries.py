"""Generated from Smithy shape ``com.amazonaws.datazone#DomainSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.domain_summary

DomainSummaries: TypeAlias = list["capo_datazone.types.domain_summary.DomainSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DomainSummaries:
    import capo_datazone.types.domain_summary

    out: DomainSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.domain_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: DomainSummaries) -> list[Any]:
    import capo_datazone.types.domain_summary

    return [
        capo_datazone.types.domain_summary._redact_sensitive(item) for item in value
    ]
