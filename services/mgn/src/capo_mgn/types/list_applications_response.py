"""Generated from Smithy shape ``com.amazonaws.mgn#ListApplicationsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.applications_list
    import capo_mgn.types.pagination_token


class ListApplicationsResponse(TypedDict, closed=True):
    items: NotRequired["capo_mgn.types.applications_list.ApplicationsList"]
    """<p>Applications list.</p>"""
    next_token: NotRequired["capo_mgn.types.pagination_token.PaginationToken"]
    """<p>Response next token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListApplicationsResponse:
    out: ListApplicationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_mgn.types.applications_list

        out["items"] = capo_mgn.types.applications_list._deserialize_json(data["items"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListApplicationsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        import capo_mgn.types.applications_list

        out["items"] = capo_mgn.types.applications_list._redact_sensitive(
            value["items"]
        )
    return out
