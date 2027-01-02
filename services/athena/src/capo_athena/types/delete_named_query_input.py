"""Generated from Smithy shape ``com.amazonaws.athena#DeleteNamedQueryInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_athena.types.named_query_id


class DeleteNamedQueryInput(TypedDict, closed=True):
    named_query_id: "capo_athena.types.named_query_id.NamedQueryId"
    """<p>The unique ID of the query to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteNamedQueryInput) -> dict:
    out: dict = {}
    return out
