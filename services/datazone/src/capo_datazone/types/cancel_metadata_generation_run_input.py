"""Generated from Smithy shape ``com.amazonaws.datazone#CancelMetadataGenerationRunInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.metadata_generation_run_identifier


class CancelMetadataGenerationRunInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the Amazon DataZone domain in which the metadata generation run is to be cancelled.</p>"""
    identifier: "capo_datazone.types.metadata_generation_run_identifier.MetadataGenerationRunIdentifier"
    """<p>The ID of the metadata generation run.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CancelMetadataGenerationRunInput) -> dict:
    out: dict = {}
    return out
