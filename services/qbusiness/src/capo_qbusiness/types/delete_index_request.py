"""Generated from Smithy shape ``com.amazonaws.qbusiness#DeleteIndexRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.index_id


class DeleteIndexRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The identifier of the Amazon Q Business application the Amazon Q Business index is linked to.</p>"""
    index_id: "capo_qbusiness.types.index_id.IndexId"
    """<p>The identifier of the Amazon Q Business index.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteIndexRequest) -> dict:
    out: dict = {}
    return out
