"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListPlanViolationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.max_results
    import capo_amplifygen3.types.next_token
    import capo_amplifygen3.types.plan_tier


class ListPlanViolationsRequest(TypedDict, closed=True):
    target_plan: "capo_amplifygen3.types.plan_tier.PlanTier"
    """<p>The plan to check the account's resources against.</p>"""
    max_results: NotRequired["capo_amplifygen3.types.max_results.MaxResults"]
    """<p>The maximum number of violations to return in one page.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>A pagination token returned from a previous request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListPlanViolationsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListPlanViolationsRequest:
    out: ListPlanViolationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("TargetPlan") is not None:
        import capo_amplifygen3.types.plan_tier

        out["target_plan"] = capo_amplifygen3.types.plan_tier.deserialize_json(
            data["TargetPlan"]
        )
    else:
        import typing

        out["target_plan"] = typing.cast(
            "capo_amplifygen3.types.plan_tier.PlanTier", ""
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
