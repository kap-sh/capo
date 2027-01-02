"""Generated from Smithy shape ``com.amazonaws.support#DescribeTrustedAdvisorCheckSummariesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_support.types.trusted_advisor_check_summary_list


class DescribeTrustedAdvisorCheckSummariesResponse(TypedDict, closed=True):
    summaries: "capo_support.types.trusted_advisor_check_summary_list.TrustedAdvisorCheckSummaryList"
    """<p>The summary information for the requested Trusted Advisor checks.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeTrustedAdvisorCheckSummariesResponse:
    out: DescribeTrustedAdvisorCheckSummariesResponse = {}  # type: ignore[typeddict-item]
    if data.get("summaries") is not None:
        import capo_support.types.trusted_advisor_check_summary_list

        out["summaries"] = (
            capo_support.types.trusted_advisor_check_summary_list._deserialize_aws_json_1_1(
                data["summaries"]
            )
        )
    else:
        out["summaries"] = []
    return out
