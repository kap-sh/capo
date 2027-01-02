"""Generated from Smithy shape ``com.amazonaws.iam#PolicyEvaluationDecisionType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

PolicyEvaluationDecisionType: TypeAlias = Literal[
    "allowed",
    "explicitDeny",
    "implicitDeny",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> PolicyEvaluationDecisionType:
    return cast(PolicyEvaluationDecisionType, text)


def _deserialize_query(el: Element) -> PolicyEvaluationDecisionType:
    return _from_query_text(el.text or "")
