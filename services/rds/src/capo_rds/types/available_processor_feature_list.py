"""Generated from Smithy shape ``com.amazonaws.rds#AvailableProcessorFeatureList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.available_processor_feature

AvailableProcessorFeatureList: TypeAlias = list[
    "capo_rds.types.available_processor_feature.AvailableProcessorFeature"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AvailableProcessorFeatureList:
    import capo_rds.types.available_processor_feature

    out: AvailableProcessorFeatureList = []
    for child in el.findall("AvailableProcessorFeature"):
        out.append(capo_rds.types.available_processor_feature._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> AvailableProcessorFeatureList:
    import capo_rds.types.available_processor_feature

    out: AvailableProcessorFeatureList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.available_processor_feature._deserialize_query(child))
    return out
