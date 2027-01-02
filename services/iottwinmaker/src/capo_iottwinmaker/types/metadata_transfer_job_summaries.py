"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#MetadataTransferJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.metadata_transfer_job_summary

MetadataTransferJobSummaries: TypeAlias = list[
    "capo_iottwinmaker.types.metadata_transfer_job_summary.MetadataTransferJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetadataTransferJobSummaries:
    import capo_iottwinmaker.types.metadata_transfer_job_summary

    out: MetadataTransferJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iottwinmaker.types.metadata_transfer_job_summary._deserialize_json(
                item
            )
        )
    return out
