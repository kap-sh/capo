"""Generated from Smithy shape ``com.amazonaws.chime#ListRoomsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.non_empty_string
    import capo_chime.types.result_max
    import capo_chime.types.string


class ListRoomsRequest(TypedDict, closed=True):
    account_id: "capo_chime.types.non_empty_string.NonEmptyString"
    """<p>The Amazon Chime account ID.</p>"""
    member_id: NotRequired["capo_chime.types.string.String"]
    """<p>The member ID (user ID or bot ID).</p>"""
    max_results: NotRequired["capo_chime.types.result_max.ResultMax"]
    """<p>The maximum number of results to return in a single call.</p>"""
    next_token: NotRequired["capo_chime.types.string.String"]
    """<p>The token to use to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListRoomsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListRoomsRequest:
    out: ListRoomsRequest = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    else:
        out["account_id"] = ""
    if data.get("MemberId") is not None:
        out["member_id"] = data["MemberId"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
