"""Generated from Smithy shape ``com.amazonaws.cloudformation#TemplateParameters``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.template_parameter

TemplateParameters: TypeAlias = list[
    "capo_cloudformation.types.template_parameter.TemplateParameter"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TemplateParameters:
    import capo_cloudformation.types.template_parameter

    out: TemplateParameters = []
    for child in el.findall("member"):
        out.append(
            capo_cloudformation.types.template_parameter._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> TemplateParameters:
    import capo_cloudformation.types.template_parameter

    out: TemplateParameters = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudformation.types.template_parameter._deserialize_query(child)
        )
    return out
