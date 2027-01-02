"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#DeleteTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.template_id


class DeleteTemplateRequest(TypedDict, closed=True):
    id: "capo_migrationhuborchestrator.types.template_id.TemplateId"
    """<p>The ID of the request to delete a migration workflow template.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteTemplateRequest) -> dict:
    out: dict = {}
    return out
