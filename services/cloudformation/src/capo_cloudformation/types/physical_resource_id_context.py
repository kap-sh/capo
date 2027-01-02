"""Generated from Smithy shape ``com.amazonaws.cloudformation#PhysicalResourceIdContext``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.physical_resource_id_context_key_value_pair

PhysicalResourceIdContext: TypeAlias = list[
    "capo_cloudformation.types.physical_resource_id_context_key_value_pair.PhysicalResourceIdContextKeyValuePair"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PhysicalResourceIdContext:
    import capo_cloudformation.types.physical_resource_id_context_key_value_pair

    out: PhysicalResourceIdContext = []
    for child in el.findall("member"):
        out.append(
            capo_cloudformation.types.physical_resource_id_context_key_value_pair._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> PhysicalResourceIdContext:
    import capo_cloudformation.types.physical_resource_id_context_key_value_pair

    out: PhysicalResourceIdContext = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudformation.types.physical_resource_id_context_key_value_pair._deserialize_query(
                child
            )
        )
    return out
