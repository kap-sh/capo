"""Generated from Smithy shape ``com.amazonaws.connect#ListWorkspaceMediaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.media_list


class ListWorkspaceMediaResponse(TypedDict, closed=True):
    media: NotRequired["capo_connect.types.media_list.MediaList"]
    """<p>A list of media assets for the workspace.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWorkspaceMediaResponse:
    out: ListWorkspaceMediaResponse = {}  # type: ignore[typeddict-item]
    if data.get("Media") is not None:
        import capo_connect.types.media_list

        out["media"] = capo_connect.types.media_list._deserialize_json(data["Media"])
    return out
