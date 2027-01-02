"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DomainReplicaDefinitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.domain_replica_definition

DomainReplicaDefinitionList: TypeAlias = list[
    "capo_customer_profiles.types.domain_replica_definition.DomainReplicaDefinition"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DomainReplicaDefinitionList:
    import capo_customer_profiles.types.domain_replica_definition

    out: DomainReplicaDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.domain_replica_definition._deserialize_json(
                item
            )
        )
    return out
