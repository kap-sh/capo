"""Generated from Smithy shape ``com.amazonaws.clouddirectory#ListDirectoriesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.directory_state
    import capo_clouddirectory.types.next_token
    import capo_clouddirectory.types.number_results


class ListDirectoriesRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_clouddirectory.types.next_token.NextToken"]
    """<p>The pagination token.</p>"""
    max_results: NotRequired["capo_clouddirectory.types.number_results.NumberResults"]
    """<p>The maximum number of results to retrieve.</p>"""
    state: NotRequired["capo_clouddirectory.types.directory_state.DirectoryState"]
    """<p>The state of the directories in the list. Can be either Enabled, Disabled, or Deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListDirectoriesRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "state" in value:
        import capo_clouddirectory.types.directory_state

        out["state"] = capo_clouddirectory.types.directory_state._serialize_json(
            value["state"]
        )
    return out
