"""Generated from Smithy shape ``com.amazonaws.codecommit#GetDifferencesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.difference_list
    import capo_codecommit.types.next_token


class GetDifferencesOutput(TypedDict, closed=True):
    differences: NotRequired["capo_codecommit.types.difference_list.DifferenceList"]
    """<p>A data type object that contains information about the differences, including whether the difference is added, modified, or deleted (A, D, M).</p>"""
    next_token: NotRequired["capo_codecommit.types.next_token.NextToken"]
    """<p>An enumeration token that can be used in a request to return the next batch of the results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDifferencesOutput:
    out: GetDifferencesOutput = {}  # type: ignore[typeddict-item]
    if data.get("differences") is not None:
        import capo_codecommit.types.difference_list

        out["differences"] = (
            capo_codecommit.types.difference_list._deserialize_aws_json_1_1(
                data["differences"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
