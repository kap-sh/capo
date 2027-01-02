"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#ListScenesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.next_token
    import capo_iottwinmaker.types.scene_summaries


class ListScenesResponse(TypedDict, closed=True):
    scene_summaries: NotRequired[
        "capo_iottwinmaker.types.scene_summaries.SceneSummaries"
    ]
    """<p>A list of objects that contain information about the scenes.</p>"""
    next_token: NotRequired["capo_iottwinmaker.types.next_token.NextToken"]
    """<p>The string that specifies the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListScenesResponse:
    out: ListScenesResponse = {}  # type: ignore[typeddict-item]
    if data.get("sceneSummaries") is not None:
        import capo_iottwinmaker.types.scene_summaries

        out["scene_summaries"] = (
            capo_iottwinmaker.types.scene_summaries._deserialize_json(
                data["sceneSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
