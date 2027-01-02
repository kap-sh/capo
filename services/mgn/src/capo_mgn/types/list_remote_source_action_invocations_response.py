"""Generated from Smithy shape ``com.amazonaws.mgn#ListRemoteSourceActionInvocationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.pagination_token
    import capo_mgn.types.remote_source_action_invocations_list


class ListRemoteSourceActionInvocationsResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_mgn.types.remote_source_action_invocations_list.RemoteSourceActionInvocationsList"
    ]
    """<p>A list of source action invocations.</p>"""
    next_token: NotRequired["capo_mgn.types.pagination_token.PaginationToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRemoteSourceActionInvocationsResponse:
    out: ListRemoteSourceActionInvocationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_mgn.types.remote_source_action_invocations_list

        out["items"] = (
            capo_mgn.types.remote_source_action_invocations_list._deserialize_json(
                data["items"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
