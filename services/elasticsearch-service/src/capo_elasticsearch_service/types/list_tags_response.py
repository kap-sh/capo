"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#ListTagsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.tag_list


class ListTagsResponse(TypedDict, closed=True):
    tag_list: NotRequired["capo_elasticsearch_service.types.tag_list.TagList"]
    """<p> List of <code>Tag</code> for the requested Elasticsearch domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsResponse:
    out: ListTagsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TagList") is not None:
        import capo_elasticsearch_service.types.tag_list

        out["tag_list"] = capo_elasticsearch_service.types.tag_list._deserialize_json(
            data["TagList"]
        )
    return out
