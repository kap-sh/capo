"""Generated from Smithy shape ``com.amazonaws.athena#GetNamedQueryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.named_query


class GetNamedQueryOutput(TypedDict, closed=True):
    named_query: NotRequired["capo_athena.types.named_query.NamedQuery"]
    """<p>Information about the query.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetNamedQueryOutput) -> dict:
    out: dict = {}
    if "named_query" in value:
        import capo_athena.types.named_query

        out["NamedQuery"] = capo_athena.types.named_query.serialize_json(
            value["named_query"]
        )
    return out


def deserialize_json(data: dict) -> GetNamedQueryOutput:
    out: GetNamedQueryOutput = {}  # type: ignore[typeddict-item]
    if data.get("NamedQuery") is not None:
        import capo_athena.types.named_query

        out["named_query"] = capo_athena.types.named_query.deserialize_json(
            data["NamedQuery"]
        )
    return out
