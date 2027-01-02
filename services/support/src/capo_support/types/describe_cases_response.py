"""Generated from Smithy shape ``com.amazonaws.support#DescribeCasesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_support.types.case_list
    import capo_support.types.next_token


class DescribeCasesResponse(TypedDict, closed=True):
    cases: NotRequired["capo_support.types.case_list.CaseList"]
    """<p>The details for the cases that match the request.</p>"""
    next_token: NotRequired["capo_support.types.next_token.NextToken"]
    """<p>A resumption point for pagination.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeCasesResponse:
    out: DescribeCasesResponse = {}  # type: ignore[typeddict-item]
    if data.get("cases") is not None:
        import capo_support.types.case_list

        out["cases"] = capo_support.types.case_list._deserialize_aws_json_1_1(
            data["cases"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
