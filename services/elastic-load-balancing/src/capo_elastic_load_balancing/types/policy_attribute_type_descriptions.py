"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#PolicyAttributeTypeDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.policy_attribute_type_description

PolicyAttributeTypeDescriptions: TypeAlias = list[
    "capo_elastic_load_balancing.types.policy_attribute_type_description.PolicyAttributeTypeDescription"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> PolicyAttributeTypeDescriptions:
    import capo_elastic_load_balancing.types.policy_attribute_type_description

    out: PolicyAttributeTypeDescriptions = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_load_balancing.types.policy_attribute_type_description.deserialize_query(
                child
            )
        )
    return out


def deserialize_query_flat(
    parent: Element, tag: str
) -> PolicyAttributeTypeDescriptions:
    import capo_elastic_load_balancing.types.policy_attribute_type_description

    out: PolicyAttributeTypeDescriptions = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_load_balancing.types.policy_attribute_type_description.deserialize_query(
                child
            )
        )
    return out
