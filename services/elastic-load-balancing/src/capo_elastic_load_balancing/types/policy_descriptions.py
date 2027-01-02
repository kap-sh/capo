"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#PolicyDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.policy_description

PolicyDescriptions: TypeAlias = list[
    "capo_elastic_load_balancing.types.policy_description.PolicyDescription"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PolicyDescriptions:
    import capo_elastic_load_balancing.types.policy_description

    out: PolicyDescriptions = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_load_balancing.types.policy_description._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> PolicyDescriptions:
    import capo_elastic_load_balancing.types.policy_description

    out: PolicyDescriptions = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_load_balancing.types.policy_description._deserialize_query(
                child
            )
        )
    return out
