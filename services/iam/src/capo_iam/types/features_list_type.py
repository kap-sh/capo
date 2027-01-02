"""Generated from Smithy shape ``com.amazonaws.iam#FeaturesListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.feature_type

FeaturesListType: TypeAlias = list["capo_iam.types.feature_type.FeatureType"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> FeaturesListType:
    import capo_iam.types.feature_type

    out: FeaturesListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.feature_type._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> FeaturesListType:
    import capo_iam.types.feature_type

    out: FeaturesListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.feature_type._deserialize_query(child))
    return out
