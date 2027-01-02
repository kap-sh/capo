"""Generated from Smithy shape ``com.amazonaws.opensearch#DeleteIndexRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_name
    import capo_opensearch.types.index_name


class DeleteIndexRequest(TypedDict, closed=True):
    domain_name: "capo_opensearch.types.domain_name.DomainName"
    index_name: "capo_opensearch.types.index_name.IndexName"
    """<p>The name of the index to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteIndexRequest) -> dict:
    out: dict = {}
    return out
