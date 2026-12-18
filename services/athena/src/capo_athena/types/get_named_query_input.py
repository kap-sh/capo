"""Generated from Smithy shape ``com.amazonaws.athena#GetNamedQueryInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_athena.types.named_query_id


class GetNamedQueryInput(TypedDict, closed=True):
    named_query_id: "capo_athena.types.named_query_id.NamedQueryId"
    """<p>The unique ID of the query. Use <a>ListNamedQueries</a> to get query IDs.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetNamedQueryInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetNamedQueryInput:
    out: GetNamedQueryInput = {}  # type: ignore[typeddict-item]
    if data.get("NamedQueryId") is not None:
        out["named_query_id"] = data["NamedQueryId"]
    else:
        out["named_query_id"] = ""
    return out
