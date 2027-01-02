"""Generated from Smithy shape ``com.amazonaws.costandusagereportservice#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_and_usage_report_service.types.tag_list


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_cost_and_usage_report_service.types.tag_list.TagList"]
    """<p>The tags assigned to the report definition resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_cost_and_usage_report_service.types.tag_list

        out["tags"] = (
            capo_cost_and_usage_report_service.types.tag_list._deserialize_aws_json_1_1(
                data["Tags"]
            )
        )
    return out
