"""Generated from Smithy shape ``com.amazonaws.mturk#ListHITsForQualificationTypeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.hit_list
    import capo_mturk.types.integer
    import capo_mturk.types.pagination_token


class ListHITsForQualificationTypeResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_mturk.types.pagination_token.PaginationToken"]
    num_results: NotRequired["capo_mturk.types.integer.Integer"]
    """<p> The number of HITs on this page in the filtered results list, equivalent to the number of HITs being returned by this call. </p>"""
    hi_ts: NotRequired["capo_mturk.types.hit_list.HITList"]
    """<p> The list of HIT elements returned by the query.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListHITsForQualificationTypeResponse:
    out: ListHITsForQualificationTypeResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("NumResults") is not None:
        out["num_results"] = data["NumResults"]
    if data.get("HITs") is not None:
        import capo_mturk.types.hit_list

        out["hi_ts"] = capo_mturk.types.hit_list._deserialize_aws_json_1_1(data["HITs"])
    return out
