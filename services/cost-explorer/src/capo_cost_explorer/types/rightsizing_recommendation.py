"""Generated from Smithy shape ``com.amazonaws.costexplorer#RightsizingRecommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.current_instance
    import capo_cost_explorer.types.finding_reason_codes
    import capo_cost_explorer.types.generic_string
    import capo_cost_explorer.types.modify_recommendation_detail
    import capo_cost_explorer.types.rightsizing_type
    import capo_cost_explorer.types.terminate_recommendation_detail


class RightsizingRecommendation(TypedDict, closed=True):
    account_id: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The account that this recommendation is for.</p>"""
    current_instance: NotRequired[
        "capo_cost_explorer.types.current_instance.CurrentInstance"
    ]
    """<p>Context regarding the current instance.</p>"""
    rightsizing_type: NotRequired[
        "capo_cost_explorer.types.rightsizing_type.RightsizingType"
    ]
    """<p>A recommendation to either terminate or modify the resource.</p>"""
    modify_recommendation_detail: NotRequired[
        "capo_cost_explorer.types.modify_recommendation_detail.ModifyRecommendationDetail"
    ]
    """<p>The details for the modification recommendations. </p>"""
    terminate_recommendation_detail: NotRequired[
        "capo_cost_explorer.types.terminate_recommendation_detail.TerminateRecommendationDetail"
    ]
    """<p>The details for termination recommendations.</p>"""
    finding_reason_codes: NotRequired[
        "capo_cost_explorer.types.finding_reason_codes.FindingReasonCodes"
    ]
    """<p>The list of possible reasons why the recommendation is generated, such as under- or over-utilization of specific metrics (for example, CPU, Memory, Network). </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RightsizingRecommendation:
    out: RightsizingRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("CurrentInstance") is not None:
        import capo_cost_explorer.types.current_instance

        out["current_instance"] = (
            capo_cost_explorer.types.current_instance._deserialize_aws_json_1_1(
                data["CurrentInstance"]
            )
        )
    if data.get("RightsizingType") is not None:
        import capo_cost_explorer.types.rightsizing_type

        out["rightsizing_type"] = (
            capo_cost_explorer.types.rightsizing_type._deserialize_aws_json_1_1(
                data["RightsizingType"]
            )
        )
    if data.get("ModifyRecommendationDetail") is not None:
        import capo_cost_explorer.types.modify_recommendation_detail

        out["modify_recommendation_detail"] = (
            capo_cost_explorer.types.modify_recommendation_detail._deserialize_aws_json_1_1(
                data["ModifyRecommendationDetail"]
            )
        )
    if data.get("TerminateRecommendationDetail") is not None:
        import capo_cost_explorer.types.terminate_recommendation_detail

        out["terminate_recommendation_detail"] = (
            capo_cost_explorer.types.terminate_recommendation_detail._deserialize_aws_json_1_1(
                data["TerminateRecommendationDetail"]
            )
        )
    if data.get("FindingReasonCodes") is not None:
        import capo_cost_explorer.types.finding_reason_codes

        out["finding_reason_codes"] = (
            capo_cost_explorer.types.finding_reason_codes._deserialize_aws_json_1_1(
                data["FindingReasonCodes"]
            )
        )
    return out
