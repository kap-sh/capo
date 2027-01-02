"""Generated from Smithy shape ``com.amazonaws.dax#ListTagsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dax.types.string
    import capo_dax.types.tag_list


class ListTagsResponse(TypedDict, closed=True):
    tags: NotRequired["capo_dax.types.tag_list.TagList"]
    """<p>A list of tags currently associated with the DAX cluster.</p>"""
    next_token: NotRequired["capo_dax.types.string.String"]
    """<p>If this value is present, there are additional results to be displayed. To retrieve them, call <code>ListTags</code> again, with <code>NextToken</code> set to this value.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsResponse:
    out: ListTagsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_dax.types.tag_list

        out["tags"] = capo_dax.types.tag_list._deserialize_aws_json_1_1(data["Tags"])
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
