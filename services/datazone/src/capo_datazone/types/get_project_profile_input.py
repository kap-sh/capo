"""Generated from Smithy shape ``com.amazonaws.datazone#GetProjectProfileInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.project_profile_id


class GetProjectProfileInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the domain.</p>"""
    identifier: "capo_datazone.types.project_profile_id.ProjectProfileId"
    """<p>The ID of the project profile.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetProjectProfileInput) -> dict:
    out: dict = {}
    return out
