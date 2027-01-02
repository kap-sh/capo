"""Generated from Smithy shape ``com.amazonaws.codecommit#Evaluation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.approval_rules_not_satisfied_list
    import capo_codecommit.types.approval_rules_satisfied_list
    import capo_codecommit.types.approved
    import capo_codecommit.types.overridden


class Evaluation(TypedDict, closed=True):
    approved: "capo_codecommit.types.approved.Approved"
    """<p>Whether the state of the pull request is approved.</p>"""
    overridden: "capo_codecommit.types.overridden.Overridden"
    """<p>Whether the approval rule requirements for the pull request have been overridden and no longer need to be met.</p>"""
    approval_rules_satisfied: NotRequired[
        "capo_codecommit.types.approval_rules_satisfied_list.ApprovalRulesSatisfiedList"
    ]
    """<p>The names of the approval rules that have had their conditions met.</p>"""
    approval_rules_not_satisfied: NotRequired[
        "capo_codecommit.types.approval_rules_not_satisfied_list.ApprovalRulesNotSatisfiedList"
    ]
    """<p>The names of the approval rules that have not had their conditions met.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Evaluation:
    out: Evaluation = {}  # type: ignore[typeddict-item]
    if data.get("approved") is not None:
        out["approved"] = data["approved"]
    else:
        out["approved"] = False
    if data.get("overridden") is not None:
        out["overridden"] = data["overridden"]
    else:
        out["overridden"] = False
    if data.get("approvalRulesSatisfied") is not None:
        import capo_codecommit.types.approval_rules_satisfied_list

        out["approval_rules_satisfied"] = (
            capo_codecommit.types.approval_rules_satisfied_list._deserialize_aws_json_1_1(
                data["approvalRulesSatisfied"]
            )
        )
    if data.get("approvalRulesNotSatisfied") is not None:
        import capo_codecommit.types.approval_rules_not_satisfied_list

        out["approval_rules_not_satisfied"] = (
            capo_codecommit.types.approval_rules_not_satisfied_list._deserialize_aws_json_1_1(
                data["approvalRulesNotSatisfied"]
            )
        )
    return out
