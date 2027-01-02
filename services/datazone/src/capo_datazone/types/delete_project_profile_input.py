"""Generated from Smithy shape ``com.amazonaws.datazone#DeleteProjectProfileInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.project_profile_id


class DeleteProjectProfileInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the domain where a project profile is deleted.</p>"""
    identifier: "capo_datazone.types.project_profile_id.ProjectProfileId"
    """<p>The ID of the project profile that is deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteProjectProfileInput) -> dict:
    out: dict = {}
    return out
