"""Generated from Smithy shape ``com.amazonaws.cloudsearch#ExpressionStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudsearch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudsearch.types.expression_status

ExpressionStatusList: TypeAlias = list[
    "capo_cloudsearch.types.expression_status.ExpressionStatus"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ExpressionStatusList:
    import capo_cloudsearch.types.expression_status

    out: ExpressionStatusList = []
    for child in el.findall("member"):
        out.append(capo_cloudsearch.types.expression_status._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ExpressionStatusList:
    import capo_cloudsearch.types.expression_status

    out: ExpressionStatusList = []
    for child in parent.findall(tag):
        out.append(capo_cloudsearch.types.expression_status._deserialize_query(child))
    return out
