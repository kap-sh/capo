"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListDomainAssociationsForAppRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.max_results
    import capo_amplifygen3.types.next_token


class ListDomainAssociationsForAppRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    max_results: NotRequired["capo_amplifygen3.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in a single response.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListDomainAssociationsForAppRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListDomainAssociationsForAppRequest:
    out: ListDomainAssociationsForAppRequest = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
