"""Generated from Smithy shape ``com.amazonaws.cloudsearch#AnalysisSchemeStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudsearch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudsearch.types.analysis_scheme_status

AnalysisSchemeStatusList: TypeAlias = list[
    "capo_cloudsearch.types.analysis_scheme_status.AnalysisSchemeStatus"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> AnalysisSchemeStatusList:
    import capo_cloudsearch.types.analysis_scheme_status

    out: AnalysisSchemeStatusList = []
    for child in el.findall("member"):
        out.append(
            capo_cloudsearch.types.analysis_scheme_status.deserialize_query(child)
        )
    return out


def deserialize_query_flat(parent: Element, tag: str) -> AnalysisSchemeStatusList:
    import capo_cloudsearch.types.analysis_scheme_status

    out: AnalysisSchemeStatusList = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudsearch.types.analysis_scheme_status.deserialize_query(child)
        )
    return out
