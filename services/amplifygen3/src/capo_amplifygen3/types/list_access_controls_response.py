"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListAccessControlsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.access_control_summary_list
    import capo_amplifygen3.types.next_token


class ListAccessControlsResponse(TypedDict, closed=True):
    access_controls: (
        "capo_amplifygen3.types.access_control_summary_list.AccessControlSummaryList"
    )
    """<p>The access control configurations.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAccessControlsResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.access_control_summary_list

    out["AccessControls"] = (
        capo_amplifygen3.types.access_control_summary_list.serialize_json(
            value["access_controls"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListAccessControlsResponse:
    out: ListAccessControlsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AccessControls") is not None:
        import capo_amplifygen3.types.access_control_summary_list

        out["access_controls"] = (
            capo_amplifygen3.types.access_control_summary_list.deserialize_json(
                data["AccessControls"]
            )
        )
    else:
        out["access_controls"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
