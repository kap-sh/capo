"""Generated from Smithy shape ``com.amazonaws.connect#ListApprovedOriginsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.next_token
    import capo_connect.types.origins_list


class ListApprovedOriginsResponse(TypedDict, closed=True):
    origins: NotRequired["capo_connect.types.origins_list.OriginsList"]
    """<p>The approved origins.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListApprovedOriginsResponse:
    out: ListApprovedOriginsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Origins") is not None:
        import capo_connect.types.origins_list

        out["origins"] = capo_connect.types.origins_list._deserialize_json(
            data["Origins"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
