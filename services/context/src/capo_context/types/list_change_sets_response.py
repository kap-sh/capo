"""Generated from Smithy shape ``com.amazonaws.context#ListChangeSetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.change_set_summary_list
    import capo_context.types.pagination_token


class ListChangeSetsResponse(TypedDict, closed=True):
    items: "capo_context.types.change_set_summary_list.ChangeSetSummaryList"
    """<p>The change set summaries. Always present, and empty when there are none. Stop paging when <code>nextToken</code> is absent, not when a page is short.</p>"""
    next_token: NotRequired["capo_context.types.pagination_token.PaginationToken"]
    """<p>Pagination cursor for the next page. Absent when no more results exist.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListChangeSetsResponse) -> dict:
    out: dict = {}
    import capo_context.types.change_set_summary_list

    out["items"] = capo_context.types.change_set_summary_list.serialize_cbor(
        value["items"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListChangeSetsResponse:
    out: ListChangeSetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_context.types.change_set_summary_list

        out["items"] = capo_context.types.change_set_summary_list.deserialize_cbor(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
