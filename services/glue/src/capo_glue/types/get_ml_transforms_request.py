"""Generated from Smithy shape ``com.amazonaws.glue#GetMLTransformsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.page_size
    import capo_glue.types.pagination_token
    import capo_glue.types.transform_filter_criteria
    import capo_glue.types.transform_sort_criteria


class GetMLTransformsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_glue.types.pagination_token.PaginationToken"]
    """<p>A paginated token to offset the results.</p>"""
    max_results: NotRequired["capo_glue.types.page_size.PageSize"]
    """<p>The maximum number of results to return.</p>"""
    filter: NotRequired[
        "capo_glue.types.transform_filter_criteria.TransformFilterCriteria"
    ]
    """<p>The filter transformation criteria.</p>"""
    sort: NotRequired["capo_glue.types.transform_sort_criteria.TransformSortCriteria"]
    """<p>The sorting criteria.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetMLTransformsRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "filter" in value:
        import capo_glue.types.transform_filter_criteria

        out["Filter"] = (
            capo_glue.types.transform_filter_criteria._serialize_aws_json_1_1(
                value["filter"]
            )
        )
    if "sort" in value:
        import capo_glue.types.transform_sort_criteria

        out["Sort"] = capo_glue.types.transform_sort_criteria._serialize_aws_json_1_1(
            value["sort"]
        )
    return out
