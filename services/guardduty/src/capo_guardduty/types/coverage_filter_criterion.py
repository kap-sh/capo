"""Generated from Smithy shape ``com.amazonaws.guardduty#CoverageFilterCriterion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.coverage_filter_condition
    import capo_guardduty.types.coverage_filter_criterion_key


class CoverageFilterCriterion(TypedDict, closed=True):
    criterion_key: NotRequired[
        "capo_guardduty.types.coverage_filter_criterion_key.CoverageFilterCriterionKey"
    ]
    """<p>An enum value representing possible filter fields.</p> <note> <p>Replace the enum value <code>CLUSTER_NAME</code> with <code>EKS_CLUSTER_NAME</code>. <code>CLUSTER_NAME</code> has been deprecated.</p> </note>"""
    filter_condition: NotRequired[
        "capo_guardduty.types.coverage_filter_condition.CoverageFilterCondition"
    ]
    """<p>Contains information about the condition.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CoverageFilterCriterion) -> dict:
    out: dict = {}
    if "criterion_key" in value:
        import capo_guardduty.types.coverage_filter_criterion_key

        out["criterionKey"] = (
            capo_guardduty.types.coverage_filter_criterion_key._serialize_json(
                value["criterion_key"]
            )
        )
    if "filter_condition" in value:
        import capo_guardduty.types.coverage_filter_condition

        out["filterCondition"] = (
            capo_guardduty.types.coverage_filter_condition._serialize_json(
                value["filter_condition"]
            )
        )
    return out
