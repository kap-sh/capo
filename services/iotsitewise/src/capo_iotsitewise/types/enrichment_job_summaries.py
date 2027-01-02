"""Generated from Smithy shape ``com.amazonaws.iotsitewise#EnrichmentJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.enrichment_job_summary

EnrichmentJobSummaries: TypeAlias = list[
    "capo_iotsitewise.types.enrichment_job_summary.EnrichmentJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EnrichmentJobSummaries:
    import capo_iotsitewise.types.enrichment_job_summary

    out: EnrichmentJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.enrichment_job_summary._deserialize_json(item)
        )
    return out
