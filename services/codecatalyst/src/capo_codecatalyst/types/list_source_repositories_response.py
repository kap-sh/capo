"""Generated from Smithy shape ``com.amazonaws.codecatalyst#ListSourceRepositoriesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecatalyst.types.list_source_repositories_items


class ListSourceRepositoriesResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_codecatalyst.types.list_source_repositories_items.ListSourceRepositoriesItems"
    ]
    """<p>Information about the source repositories.</p>"""
    next_token: NotRequired["str"]
    """<p>A token returned from a call to this API to indicate the next batch of results to return, if any.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSourceRepositoriesResponse:
    out: ListSourceRepositoriesResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_codecatalyst.types.list_source_repositories_items

        out["items"] = (
            capo_codecatalyst.types.list_source_repositories_items._deserialize_json(
                data["items"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
