"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListAppsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_summary_list
    import capo_amplifygen3.types.next_token


class ListAppsResponse(TypedDict, closed=True):
    apps: "capo_amplifygen3.types.app_summary_list.AppSummaryList"
    """<p>The Gen 3 apps.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAppsResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.app_summary_list

    out["Apps"] = capo_amplifygen3.types.app_summary_list.serialize_json(value["apps"])
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListAppsResponse:
    out: ListAppsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Apps") is not None:
        import capo_amplifygen3.types.app_summary_list

        out["apps"] = capo_amplifygen3.types.app_summary_list.deserialize_json(
            data["Apps"]
        )
    else:
        out["apps"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
