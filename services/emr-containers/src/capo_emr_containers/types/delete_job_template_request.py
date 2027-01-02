"""Generated from Smithy shape ``com.amazonaws.emrcontainers#DeleteJobTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.resource_id_string


class DeleteJobTemplateRequest(TypedDict, closed=True):
    id: "capo_emr_containers.types.resource_id_string.ResourceIdString"
    """<p>The ID of the job template that will be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteJobTemplateRequest) -> dict:
    out: dict = {}
    return out
