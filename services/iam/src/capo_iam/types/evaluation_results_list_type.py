"""Generated from Smithy shape ``com.amazonaws.iam#EvaluationResultsListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.evaluation_result

EvaluationResultsListType: TypeAlias = list[
    "capo_iam.types.evaluation_result.EvaluationResult"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> EvaluationResultsListType:
    import capo_iam.types.evaluation_result

    out: EvaluationResultsListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.evaluation_result._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> EvaluationResultsListType:
    import capo_iam.types.evaluation_result

    out: EvaluationResultsListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.evaluation_result._deserialize_query(child))
    return out
