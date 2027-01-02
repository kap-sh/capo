"""Generated from Smithy shape ``com.amazonaws.mturk#ListQualificationRequestsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.entity_id
    import capo_mturk.types.pagination_token
    import capo_mturk.types.result_size


class ListQualificationRequestsRequest(TypedDict, closed=True):
    qualification_type_id: NotRequired["capo_mturk.types.entity_id.EntityId"]
    """<p>The ID of the QualificationType.</p>"""
    next_token: NotRequired["capo_mturk.types.pagination_token.PaginationToken"]
    max_results: NotRequired["capo_mturk.types.result_size.ResultSize"]
    """<p> The maximum number of results to return in a single call. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListQualificationRequestsRequest) -> dict:
    out: dict = {}
    if "qualification_type_id" in value:
        out["QualificationTypeId"] = value["qualification_type_id"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
