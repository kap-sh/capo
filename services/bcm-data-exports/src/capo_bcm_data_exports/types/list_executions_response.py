"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#ListExecutionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_data_exports.types.execution_reference_list
    import capo_bcm_data_exports.types.next_page_token


class ListExecutionsResponse(TypedDict, closed=True):
    executions: NotRequired[
        "capo_bcm_data_exports.types.execution_reference_list.ExecutionReferenceList"
    ]
    """<p>The list of executions.</p>"""
    next_token: NotRequired["capo_bcm_data_exports.types.next_page_token.NextPageToken"]
    """<p>The token to retrieve the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListExecutionsResponse:
    out: ListExecutionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Executions") is not None:
        import capo_bcm_data_exports.types.execution_reference_list

        out["executions"] = (
            capo_bcm_data_exports.types.execution_reference_list._deserialize_aws_json_1_1(
                data["Executions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
