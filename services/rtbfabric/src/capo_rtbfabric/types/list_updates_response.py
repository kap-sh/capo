"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ListUpdatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.update_summary_list


class ListUpdatesResponse(TypedDict, closed=True):
    updates: "capo_rtbfabric.types.update_summary_list.UpdateSummaryList"
    """<p>The updates on this page.</p>"""
    next_token: NotRequired["str"]
    """<p>If nextToken is returned, there are more results available. Make the call again using the returned token to retrieve the next page.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListUpdatesResponse) -> dict:
    out: dict = {}
    import capo_rtbfabric.types.update_summary_list

    out["updates"] = capo_rtbfabric.types.update_summary_list.serialize_json(
        value["updates"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListUpdatesResponse:
    out: ListUpdatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("updates") is not None:
        import capo_rtbfabric.types.update_summary_list

        out["updates"] = capo_rtbfabric.types.update_summary_list.deserialize_json(
            data["updates"]
        )
    else:
        out["updates"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
