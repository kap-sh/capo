"""Generated from Smithy shape ``com.amazonaws.datazone#GetJobRunInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.run_identifier


class GetJobRunInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the domain.</p>"""
    identifier: "capo_datazone.types.run_identifier.RunIdentifier"
    """<p>The ID of the job run.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetJobRunInput) -> dict:
    out: dict = {}
    return out
