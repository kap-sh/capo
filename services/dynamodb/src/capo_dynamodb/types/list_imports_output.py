"""Generated from Smithy shape ``com.amazonaws.dynamodb#ListImportsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.import_next_token
    import capo_dynamodb.types.import_summary_list


class ListImportsOutput(TypedDict, closed=True):
    import_summary_list: NotRequired[
        "capo_dynamodb.types.import_summary_list.ImportSummaryList"
    ]
    """<p> A list of <code>ImportSummary</code> objects. </p>"""
    next_token: NotRequired["capo_dynamodb.types.import_next_token.ImportNextToken"]
    """<p> If this value is returned, there are additional results to be displayed. To retrieve them, call <code>ListImports</code> again, with <code>NextToken</code> set to this value. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListImportsOutput:
    out: ListImportsOutput = {}  # type: ignore[typeddict-item]
    if data.get("ImportSummaryList") is not None:
        import capo_dynamodb.types.import_summary_list

        out["import_summary_list"] = (
            capo_dynamodb.types.import_summary_list._deserialize_aws_json_1_0(
                data["ImportSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
