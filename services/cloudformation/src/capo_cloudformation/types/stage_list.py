"""Generated from Smithy shape ``com.amazonaws.cloudformation#StageList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.template_stage

StageList: TypeAlias = list["capo_cloudformation.types.template_stage.TemplateStage"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> StageList:
    import capo_cloudformation.types.template_stage

    out: StageList = []
    for child in el.findall("member"):
        out.append(capo_cloudformation.types.template_stage._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> StageList:
    import capo_cloudformation.types.template_stage

    out: StageList = []
    for child in parent.findall(tag):
        out.append(capo_cloudformation.types.template_stage._deserialize_query(child))
    return out
