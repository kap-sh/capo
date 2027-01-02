"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#ListBenefitApplicationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.benefit_application_summaries


class ListBenefitApplicationsOutput(TypedDict, closed=True):
    benefit_application_summaries: NotRequired[
        "capo_partnercentral_benefits.types.benefit_application_summaries.BenefitApplicationSummaries"
    ]
    """<p>A list of benefit application summaries matching the specified criteria.</p>"""
    next_token: NotRequired["str"]
    """<p>A pagination token to retrieve the next set of results, if more results are available.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListBenefitApplicationsOutput:
    out: ListBenefitApplicationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("BenefitApplicationSummaries") is not None:
        import capo_partnercentral_benefits.types.benefit_application_summaries

        out["benefit_application_summaries"] = (
            capo_partnercentral_benefits.types.benefit_application_summaries._deserialize_aws_json_1_0(
                data["BenefitApplicationSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
