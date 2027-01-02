"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#ListBenefitAllocationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.benefit_allocation_summaries


class ListBenefitAllocationsOutput(TypedDict, closed=True):
    benefit_allocation_summaries: NotRequired[
        "capo_partnercentral_benefits.types.benefit_allocation_summaries.BenefitAllocationSummaries"
    ]
    """<p>A list of benefit allocation summaries matching the specified criteria.</p>"""
    next_token: NotRequired["str"]
    """<p>A pagination token to retrieve the next set of results, if more results are available.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListBenefitAllocationsOutput:
    out: ListBenefitAllocationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("BenefitAllocationSummaries") is not None:
        import capo_partnercentral_benefits.types.benefit_allocation_summaries

        out["benefit_allocation_summaries"] = (
            capo_partnercentral_benefits.types.benefit_allocation_summaries._deserialize_aws_json_1_0(
                data["BenefitAllocationSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
