"""Generated from Smithy shape ``com.amazonaws.context#ListConnectionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.connection_summary_list
    import capo_context.types.pagination_token


class ListConnectionsResponse(TypedDict, closed=True):
    items: "capo_context.types.connection_summary_list.ConnectionSummaryList"
    """<p>The connections in your account, as summaries. Always present, and empty when the account has no connections.</p>"""
    next_token: NotRequired["capo_context.types.pagination_token.PaginationToken"]
    """<p>Pagination cursor for the next page. Absent when no more results exist.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListConnectionsResponse) -> dict:
    out: dict = {}
    import capo_context.types.connection_summary_list

    out["items"] = capo_context.types.connection_summary_list.serialize_cbor(
        value["items"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListConnectionsResponse:
    out: ListConnectionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_context.types.connection_summary_list

        out["items"] = capo_context.types.connection_summary_list.deserialize_cbor(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
