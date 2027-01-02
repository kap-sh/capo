"""Generated from Smithy shape ``com.amazonaws.support#ResolveCaseResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_support.types.case_status


class ResolveCaseResponse(TypedDict, closed=True):
    initial_case_status: NotRequired["capo_support.types.case_status.CaseStatus"]
    """<p>The status of the case when the <a>ResolveCase</a> request was sent.</p>"""
    final_case_status: NotRequired["capo_support.types.case_status.CaseStatus"]
    """<p>The status of the case after the <a>ResolveCase</a> request was processed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResolveCaseResponse:
    out: ResolveCaseResponse = {}  # type: ignore[typeddict-item]
    if data.get("initialCaseStatus") is not None:
        out["initial_case_status"] = data["initialCaseStatus"]
    if data.get("finalCaseStatus") is not None:
        out["final_case_status"] = data["finalCaseStatus"]
    return out
