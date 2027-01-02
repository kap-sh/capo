"""Generated from Smithy shape ``com.amazonaws.mturk#ListWorkersWithQualificationTypeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.integer
    import capo_mturk.types.pagination_token
    import capo_mturk.types.qualification_list


class ListWorkersWithQualificationTypeResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_mturk.types.pagination_token.PaginationToken"]
    num_results: NotRequired["capo_mturk.types.integer.Integer"]
    """<p> The number of Qualifications on this page in the filtered results list, equivalent to the number of Qualifications being returned by this call.</p>"""
    qualifications: NotRequired["capo_mturk.types.qualification_list.QualificationList"]
    """<p> The list of Qualification elements returned by this call. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListWorkersWithQualificationTypeResponse:
    out: ListWorkersWithQualificationTypeResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("NumResults") is not None:
        out["num_results"] = data["NumResults"]
    if data.get("Qualifications") is not None:
        import capo_mturk.types.qualification_list

        out["qualifications"] = (
            capo_mturk.types.qualification_list._deserialize_aws_json_1_1(
                data["Qualifications"]
            )
        )
    return out
