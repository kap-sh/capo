"""Generated from Smithy shape ``com.amazonaws.athena#BatchGetNamedQueryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.named_query_list
    import capo_athena.types.unprocessed_named_query_id_list


class BatchGetNamedQueryOutput(TypedDict, closed=True):
    named_queries: NotRequired["capo_athena.types.named_query_list.NamedQueryList"]
    """<p>Information about the named query IDs submitted.</p>"""
    unprocessed_named_query_ids: NotRequired[
        "capo_athena.types.unprocessed_named_query_id_list.UnprocessedNamedQueryIdList"
    ]
    """<p>Information about provided query IDs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetNamedQueryOutput:
    out: BatchGetNamedQueryOutput = {}  # type: ignore[typeddict-item]
    if data.get("NamedQueries") is not None:
        import capo_athena.types.named_query_list

        out["named_queries"] = capo_athena.types.named_query_list._deserialize_json(
            data["NamedQueries"]
        )
    if data.get("UnprocessedNamedQueryIds") is not None:
        import capo_athena.types.unprocessed_named_query_id_list

        out["unprocessed_named_query_ids"] = (
            capo_athena.types.unprocessed_named_query_id_list._deserialize_json(
                data["UnprocessedNamedQueryIds"]
            )
        )
    return out
