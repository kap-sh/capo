"""Generated from Smithy shape ``com.amazonaws.workspacesweb#ListTrustStoresResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.pagination_token
    import capo_workspaces_web.types.trust_store_summary_list


class ListTrustStoresResponse(TypedDict, closed=True):
    trust_stores: NotRequired[
        "capo_workspaces_web.types.trust_store_summary_list.TrustStoreSummaryList"
    ]
    """<p>The trust stores.</p>"""
    next_token: NotRequired[
        "capo_workspaces_web.types.pagination_token.PaginationToken"
    ]
    """<p>The pagination token used to retrieve the next page of results for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTrustStoresResponse:
    out: ListTrustStoresResponse = {}  # type: ignore[typeddict-item]
    if data.get("trustStores") is not None:
        import capo_workspaces_web.types.trust_store_summary_list

        out["trust_stores"] = (
            capo_workspaces_web.types.trust_store_summary_list._deserialize_json(
                data["trustStores"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
