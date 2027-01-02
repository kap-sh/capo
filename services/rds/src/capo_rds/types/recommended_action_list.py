"""Generated from Smithy shape ``com.amazonaws.rds#RecommendedActionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.recommended_action

RecommendedActionList: TypeAlias = list[
    "capo_rds.types.recommended_action.RecommendedAction"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RecommendedActionList:
    import capo_rds.types.recommended_action

    out: RecommendedActionList = []
    for child in el.findall("member"):
        out.append(capo_rds.types.recommended_action._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> RecommendedActionList:
    import capo_rds.types.recommended_action

    out: RecommendedActionList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.recommended_action._deserialize_query(child))
    return out
