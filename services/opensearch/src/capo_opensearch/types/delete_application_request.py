"""Generated from Smithy shape ``com.amazonaws.opensearch#DeleteApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.id


class DeleteApplicationRequest(TypedDict, closed=True):
    id: "capo_opensearch.types.id.Id"
    """<p>The unique identifier of the OpenSearch application to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteApplicationRequest) -> dict:
    out: dict = {}
    return out
