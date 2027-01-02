"""Generated from Smithy shape ``com.amazonaws.cloudformation#RequiredActivatedTypes``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.required_activated_type

RequiredActivatedTypes: TypeAlias = list[
    "capo_cloudformation.types.required_activated_type.RequiredActivatedType"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RequiredActivatedTypes:
    import capo_cloudformation.types.required_activated_type

    out: RequiredActivatedTypes = []
    for child in el.findall("member"):
        out.append(
            capo_cloudformation.types.required_activated_type._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> RequiredActivatedTypes:
    import capo_cloudformation.types.required_activated_type

    out: RequiredActivatedTypes = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudformation.types.required_activated_type._deserialize_query(child)
        )
    return out
