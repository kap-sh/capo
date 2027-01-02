"""Generated from Smithy shape ``com.amazonaws.lakeformation#ListLFTagsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.lf_tags_list
    import capo_lakeformation.types.token


class ListLFTagsResponse(TypedDict, closed=True):
    lf_tags: NotRequired["capo_lakeformation.types.lf_tags_list.LFTagsList"]
    """<p>A list of LF-tags that the requested has permission to view.</p>"""
    next_token: NotRequired["capo_lakeformation.types.token.Token"]
    """<p>A continuation token, present if the current list segment is not the last.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLFTagsResponse:
    out: ListLFTagsResponse = {}  # type: ignore[typeddict-item]
    if data.get("LFTags") is not None:
        import capo_lakeformation.types.lf_tags_list

        out["lf_tags"] = capo_lakeformation.types.lf_tags_list._deserialize_json(
            data["LFTags"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
