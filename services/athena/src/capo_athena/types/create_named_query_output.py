"""Generated from Smithy shape ``com.amazonaws.athena#CreateNamedQueryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.named_query_id


class CreateNamedQueryOutput(TypedDict, closed=True):
    named_query_id: NotRequired["capo_athena.types.named_query_id.NamedQueryId"]
    """<p>The unique ID of the query.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateNamedQueryOutput) -> dict:
    out: dict = {}
    if "named_query_id" in value:
        out["NamedQueryId"] = value["named_query_id"]
    return out


def deserialize_json(data: dict) -> CreateNamedQueryOutput:
    out: CreateNamedQueryOutput = {}  # type: ignore[typeddict-item]
    if data.get("NamedQueryId") is not None:
        out["named_query_id"] = data["NamedQueryId"]
    return out
