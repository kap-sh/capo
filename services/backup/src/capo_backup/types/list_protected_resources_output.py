"""Generated from Smithy shape ``com.amazonaws.backup#ListProtectedResourcesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.protected_resources_list
    import capo_backup.types.string


class ListProtectedResourcesOutput(TypedDict, closed=True):
    results: NotRequired[
        "capo_backup.types.protected_resources_list.ProtectedResourcesList"
    ]
    """<p>An array of resources successfully backed up by Backup including the time the resource was saved, an Amazon Resource Name (ARN) of the resource, and a resource type.</p>"""
    next_token: NotRequired["capo_backup.types.string.string"]
    """<p>The next item following a partial list of returned items. For example, if a request is made to return <code>MaxResults</code> number of items, <code>NextToken</code> allows you to return more items in your list starting at the location pointed to by the next token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListProtectedResourcesOutput:
    out: ListProtectedResourcesOutput = {}  # type: ignore[typeddict-item]
    if data.get("Results") is not None:
        import capo_backup.types.protected_resources_list

        out["results"] = capo_backup.types.protected_resources_list._deserialize_json(
            data["Results"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
