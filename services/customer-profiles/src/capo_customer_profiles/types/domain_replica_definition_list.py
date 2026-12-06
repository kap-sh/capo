"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DomainReplicaDefinitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.domain_replica_definition

DomainReplicaDefinitionList: TypeAlias = list[
    "capo_customer_profiles.types.domain_replica_definition.DomainReplicaDefinition"
]


# --- restJson1 ser/de ---
def serialize_json(value: DomainReplicaDefinitionList) -> list:
    import capo_customer_profiles.types.domain_replica_definition

    out: list = []
    for item in value:
        out.append(
            capo_customer_profiles.types.domain_replica_definition.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> DomainReplicaDefinitionList:
    import capo_customer_profiles.types.domain_replica_definition

    out: DomainReplicaDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.domain_replica_definition.deserialize_json(
                item
            )
        )
    return out
