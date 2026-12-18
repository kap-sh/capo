"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetAppsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string


class GetAppsRequest(TypedDict, closed=True):
    page_size: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The maximum number of items to include in each page of a paginated response. This parameter is not supported for application, campaign, and journey metrics.</p>"""
    token: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The NextToken string that specifies which page of results to return in a paginated response.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAppsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAppsRequest:
    out: GetAppsRequest = {}  # type: ignore[typeddict-item]
    if data.get("PageSize") is not None:
        out["page_size"] = data["PageSize"]
    if data.get("Token") is not None:
        out["token"] = data["Token"]
    return out
