"""Generated from Smithy shape ``com.amazonaws.mediastore#ListTagsForResourceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediastore.types.tag_list


class ListTagsForResourceOutput(TypedDict, closed=True):
    tags: NotRequired["capo_mediastore.types.tag_list.TagList"]
    """<p>An array of key:value pairs that are assigned to the container.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsForResourceOutput:
    out: ListTagsForResourceOutput = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_mediastore.types.tag_list

        out["tags"] = capo_mediastore.types.tag_list._deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out
