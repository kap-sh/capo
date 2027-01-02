"""Generated from Smithy shape ``com.amazonaws.redshift#RecommendationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.recommendation

RecommendationList: TypeAlias = list[
    "capo_redshift.types.recommendation.Recommendation"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RecommendationList:
    import capo_redshift.types.recommendation

    out: RecommendationList = []
    for child in el.findall("Recommendation"):
        out.append(capo_redshift.types.recommendation._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> RecommendationList:
    import capo_redshift.types.recommendation

    out: RecommendationList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.recommendation._deserialize_query(child))
    return out
