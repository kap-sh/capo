"""Generated from Smithy shape ``com.amazonaws.ssmsap#ListSubCheckResultsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.next_token
    import capo_ssm_sap.types.sub_check_result_list


class ListSubCheckResultsOutput(TypedDict, closed=True):
    sub_check_results: NotRequired[
        "capo_ssm_sap.types.sub_check_result_list.SubCheckResultList"
    ]
    """<p>The sub-check results of a configuration check operation.</p>"""
    next_token: NotRequired["capo_ssm_sap.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSubCheckResultsOutput:
    out: ListSubCheckResultsOutput = {}  # type: ignore[typeddict-item]
    if data.get("SubCheckResults") is not None:
        import capo_ssm_sap.types.sub_check_result_list

        out["sub_check_results"] = (
            capo_ssm_sap.types.sub_check_result_list._deserialize_json(
                data["SubCheckResults"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
