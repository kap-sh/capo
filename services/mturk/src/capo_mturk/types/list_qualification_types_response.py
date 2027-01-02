"""Generated from Smithy shape ``com.amazonaws.mturk#ListQualificationTypesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.integer
    import capo_mturk.types.pagination_token
    import capo_mturk.types.qualification_type_list


class ListQualificationTypesResponse(TypedDict, closed=True):
    num_results: NotRequired["capo_mturk.types.integer.Integer"]
    """<p> The number of Qualification types on this page in the filtered results list, equivalent to the number of types this operation returns. </p>"""
    next_token: NotRequired["capo_mturk.types.pagination_token.PaginationToken"]
    qualification_types: NotRequired[
        "capo_mturk.types.qualification_type_list.QualificationTypeList"
    ]
    """<p> The list of QualificationType elements returned by the query. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListQualificationTypesResponse:
    out: ListQualificationTypesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NumResults") is not None:
        out["num_results"] = data["NumResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("QualificationTypes") is not None:
        import capo_mturk.types.qualification_type_list

        out["qualification_types"] = (
            capo_mturk.types.qualification_type_list._deserialize_aws_json_1_1(
                data["QualificationTypes"]
            )
        )
    return out
