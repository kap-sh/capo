"""Generated from Smithy shape ``com.amazonaws.cloudformation#UnprocessedTypeConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.type_configuration_identifier

UnprocessedTypeConfigurations: TypeAlias = list[
    "capo_cloudformation.types.type_configuration_identifier.TypeConfigurationIdentifier"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> UnprocessedTypeConfigurations:
    import capo_cloudformation.types.type_configuration_identifier

    out: UnprocessedTypeConfigurations = []
    for child in el.findall("member"):
        out.append(
            capo_cloudformation.types.type_configuration_identifier._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> UnprocessedTypeConfigurations:
    import capo_cloudformation.types.type_configuration_identifier

    out: UnprocessedTypeConfigurations = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudformation.types.type_configuration_identifier._deserialize_query(
                child
            )
        )
    return out
