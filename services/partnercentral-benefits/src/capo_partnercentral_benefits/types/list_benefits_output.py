"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#ListBenefitsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.benefit_summaries


class ListBenefitsOutput(TypedDict, closed=True):
    benefit_summaries: NotRequired[
        "capo_partnercentral_benefits.types.benefit_summaries.BenefitSummaries"
    ]
    """<p>A list of benefit summaries matching the specified criteria.</p>"""
    next_token: NotRequired["str"]
    """<p>A pagination token to retrieve the next set of results, if more results are available.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListBenefitsOutput:
    out: ListBenefitsOutput = {}  # type: ignore[typeddict-item]
    if data.get("BenefitSummaries") is not None:
        import capo_partnercentral_benefits.types.benefit_summaries

        out["benefit_summaries"] = (
            capo_partnercentral_benefits.types.benefit_summaries._deserialize_aws_json_1_0(
                data["BenefitSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
