"""Generated from Smithy shape ``com.amazonaws.apiportal#ListManagedApisResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.managed_api_list
    import capo_apiportal.types.next_token


class ListManagedApisResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_apiportal.types.next_token.NextToken"]
    """The token to pass in the next request to get the next page. Absent when there are no more results."""
    items: "capo_apiportal.types.managed_api_list.ManagedApiList"
    """The Managed APIs in this page of results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListManagedApisResponse) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    import capo_apiportal.types.managed_api_list

    out["items"] = capo_apiportal.types.managed_api_list.serialize_json(value["items"])
    return out


def deserialize_json(data: dict) -> ListManagedApisResponse:
    out: ListManagedApisResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("items") is not None:
        import capo_apiportal.types.managed_api_list

        out["items"] = capo_apiportal.types.managed_api_list.deserialize_json(
            data["items"]
        )
    else:
        out["items"] = []
    return out
