"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListSseConnectsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.next_token
    import capo_networkmanager.types.sse_connect_list


class ListSseConnectsResponse(TypedDict, closed=True):
    sse_connects: "capo_networkmanager.types.sse_connect_list.SseConnectList"
    """<p>The SSE connects.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSseConnectsResponse) -> dict:
    out: dict = {}
    import capo_networkmanager.types.sse_connect_list

    out["SseConnects"] = capo_networkmanager.types.sse_connect_list.serialize_json(
        value["sse_connects"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListSseConnectsResponse:
    out: ListSseConnectsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SseConnects") is not None:
        import capo_networkmanager.types.sse_connect_list

        out["sse_connects"] = (
            capo_networkmanager.types.sse_connect_list.deserialize_json(
                data["SseConnects"]
            )
        )
    else:
        out["sse_connects"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
