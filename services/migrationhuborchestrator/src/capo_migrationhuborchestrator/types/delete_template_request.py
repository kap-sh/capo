"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#DeleteTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.template_id


class DeleteTemplateRequest(TypedDict, closed=True):
    id: "capo_migrationhuborchestrator.types.template_id.TemplateId"
    """<p>The ID of the request to delete a migration workflow template.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteTemplateRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteTemplateRequest:
    out: DeleteTemplateRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    return out
