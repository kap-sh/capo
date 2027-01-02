"""Generated from Smithy shape ``com.amazonaws.glue#ListSessionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.orchestration_name_string
    import capo_glue.types.orchestration_token
    import capo_glue.types.page_size
    import capo_glue.types.tags_map


class ListSessionsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_glue.types.orchestration_token.OrchestrationToken"]
    """<p>The token for the next set of results, or null if there are no more result. </p>"""
    max_results: NotRequired["capo_glue.types.page_size.PageSize"]
    """<p>The maximum number of results. </p>"""
    tags: NotRequired["capo_glue.types.tags_map.TagsMap"]
    """<p>Tags belonging to the session. </p>"""
    request_origin: NotRequired[
        "capo_glue.types.orchestration_name_string.OrchestrationNameString"
    ]
    """<p>The origin of the request. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListSessionsRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "tags" in value:
        import capo_glue.types.tags_map

        out["Tags"] = capo_glue.types.tags_map._serialize_aws_json_1_1(value["tags"])
    if "request_origin" in value:
        out["RequestOrigin"] = value["request_origin"]
    return out
