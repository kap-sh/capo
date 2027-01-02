"""Generated from Smithy shape ``com.amazonaws.cloudformation#TypeConfigurationDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.type_configuration_details

TypeConfigurationDetailsList: TypeAlias = list[
    "capo_cloudformation.types.type_configuration_details.TypeConfigurationDetails"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TypeConfigurationDetailsList:
    import capo_cloudformation.types.type_configuration_details

    out: TypeConfigurationDetailsList = []
    for child in el.findall("member"):
        out.append(
            capo_cloudformation.types.type_configuration_details._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> TypeConfigurationDetailsList:
    import capo_cloudformation.types.type_configuration_details

    out: TypeConfigurationDetailsList = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudformation.types.type_configuration_details._deserialize_query(
                child
            )
        )
    return out
