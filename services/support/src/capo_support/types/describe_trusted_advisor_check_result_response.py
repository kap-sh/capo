"""Generated from Smithy shape ``com.amazonaws.support#DescribeTrustedAdvisorCheckResultResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_support.types.trusted_advisor_check_result


class DescribeTrustedAdvisorCheckResultResponse(TypedDict, closed=True):
    result: NotRequired[
        "capo_support.types.trusted_advisor_check_result.TrustedAdvisorCheckResult"
    ]
    """<p>The detailed results of the Trusted Advisor check.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeTrustedAdvisorCheckResultResponse:
    out: DescribeTrustedAdvisorCheckResultResponse = {}  # type: ignore[typeddict-item]
    if data.get("result") is not None:
        import capo_support.types.trusted_advisor_check_result

        out["result"] = (
            capo_support.types.trusted_advisor_check_result._deserialize_aws_json_1_1(
                data["result"]
            )
        )
    return out
