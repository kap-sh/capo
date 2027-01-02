"""Generated from Smithy shape ``com.amazonaws.iam#EvalDecisionDetailsType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.eval_decision_source_type
    import capo_iam.types.policy_evaluation_decision_type

EvalDecisionDetailsType: TypeAlias = dict[
    "capo_iam.types.eval_decision_source_type.EvalDecisionSourceType",
    "capo_iam.types.policy_evaluation_decision_type.PolicyEvaluationDecisionType",
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> EvalDecisionDetailsType:
    out: EvalDecisionDetailsType = {}
    for entry in el.findall("entry"):
        key_element = entry.find("key")
        value_element = entry.find("value")
        if key_element is None or value_element is None:
            continue
        key = str(key_element.text or "")
        import capo_iam.types.policy_evaluation_decision_type

        value = capo_iam.types.policy_evaluation_decision_type._deserialize_query(
            value_element
        )
        out[key] = value
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> EvalDecisionDetailsType:
    out: EvalDecisionDetailsType = {}
    for entry in parent.findall(tag):
        key_element = entry.find("key")
        value_element = entry.find("value")
        if key_element is None or value_element is None:
            continue
        key = str(key_element.text or "")
        import capo_iam.types.policy_evaluation_decision_type

        value = capo_iam.types.policy_evaluation_decision_type._deserialize_query(
            value_element
        )
        out[key] = value
    return out
