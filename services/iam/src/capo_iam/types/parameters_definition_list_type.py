"""Generated from Smithy shape ``com.amazonaws.iam#parametersDefinitionListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.parameter_definition

parametersDefinitionListType: TypeAlias = list[
    "capo_iam.types.parameter_definition.ParameterDefinition"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> parametersDefinitionListType:
    import capo_iam.types.parameter_definition

    out: parametersDefinitionListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.parameter_definition._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> parametersDefinitionListType:
    import capo_iam.types.parameter_definition

    out: parametersDefinitionListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.parameter_definition._deserialize_query(child))
    return out
