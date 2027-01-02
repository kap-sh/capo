"""Generated from Smithy shape ``com.amazonaws.rds#RecommendedActionParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.recommended_action_parameter

RecommendedActionParameterList: TypeAlias = list[
    "capo_rds.types.recommended_action_parameter.RecommendedActionParameter"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RecommendedActionParameterList:
    import capo_rds.types.recommended_action_parameter

    out: RecommendedActionParameterList = []
    for child in el.findall("member"):
        out.append(
            capo_rds.types.recommended_action_parameter._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> RecommendedActionParameterList:
    import capo_rds.types.recommended_action_parameter

    out: RecommendedActionParameterList = []
    for child in parent.findall(tag):
        out.append(
            capo_rds.types.recommended_action_parameter._deserialize_query(child)
        )
    return out
