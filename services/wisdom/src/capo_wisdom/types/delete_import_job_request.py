"""Generated from Smithy shape ``com.amazonaws.wisdom#DeleteImportJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wisdom.types.uuid
    import capo_wisdom.types.uuid_or_arn


class DeleteImportJobRequest(TypedDict, closed=True):
    knowledge_base_id: "capo_wisdom.types.uuid_or_arn.UuidOrArn"
    """<p>The identifier of the knowledge base. This should not be a QUICK_RESPONSES type knowledge base if you're storing Wisdom Content resource to it.</p>"""
    import_job_id: "capo_wisdom.types.uuid.Uuid"
    """<p>The identifier of the import job to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteImportJobRequest) -> dict:
    out: dict = {}
    return out
