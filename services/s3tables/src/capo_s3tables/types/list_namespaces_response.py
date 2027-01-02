"""Generated from Smithy shape ``com.amazonaws.s3tables#ListNamespacesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.namespace_summary_list
    import capo_s3tables.types.next_token


class ListNamespacesResponse(TypedDict, closed=True):
    namespaces: "capo_s3tables.types.namespace_summary_list.NamespaceSummaryList"
    """<p>A list of namespaces.</p>"""
    continuation_token: NotRequired["capo_s3tables.types.next_token.NextToken"]
    """<p>The <code>ContinuationToken</code> for pagination of the list results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListNamespacesResponse:
    out: ListNamespacesResponse = {}  # type: ignore[typeddict-item]
    if data.get("namespaces") is not None:
        import capo_s3tables.types.namespace_summary_list

        out["namespaces"] = (
            capo_s3tables.types.namespace_summary_list._deserialize_json(
                data["namespaces"]
            )
        )
    else:
        out["namespaces"] = []
    if data.get("continuationToken") is not None:
        out["continuation_token"] = data["continuationToken"]
    return out
