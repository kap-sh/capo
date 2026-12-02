"""Generated from Smithy shape ``com.amazonaws.appmonetization#ListAppsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_list
    import capo_appmonetization.types.next_token


class ListAppsResponse(TypedDict, closed=True):
    apps: "capo_appmonetization.types.app_list.AppList"
    """The page of apps owned by the caller's account."""
    next_token: NotRequired["capo_appmonetization.types.next_token.NextToken"]
    """An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListAppsResponse) -> dict:
    out: dict = {}
    import capo_appmonetization.types.app_list

    out["apps"] = capo_appmonetization.types.app_list.serialize_json(value["apps"])
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListAppsResponse:
    out: ListAppsResponse = {}  # type: ignore[typeddict-item]
    if data.get("apps") is not None:
        import capo_appmonetization.types.app_list

        out["apps"] = capo_appmonetization.types.app_list.deserialize_json(data["apps"])
    else:
        out["apps"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
