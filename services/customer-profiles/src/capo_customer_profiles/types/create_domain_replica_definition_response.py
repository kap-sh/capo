"""Generated from Smithy shape ``com.amazonaws.customerprofiles#CreateDomainReplicaDefinitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_customer_profiles.errors import DeserializationError

if TYPE_CHECKING:
    import capo_customer_profiles.types.domain_replica_definition


class CreateDomainReplicaDefinitionResponse(TypedDict, closed=True):
    domain_replica_definition: (
        "capo_customer_profiles.types.domain_replica_definition.DomainReplicaDefinition"
    )
    """<p>The replica definition that was created.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateDomainReplicaDefinitionResponse) -> dict:
    out: dict = {}
    import capo_customer_profiles.types.domain_replica_definition

    out["DomainReplicaDefinition"] = (
        capo_customer_profiles.types.domain_replica_definition.serialize_json(
            value["domain_replica_definition"]
        )
    )
    return out


def deserialize_json(data: dict) -> CreateDomainReplicaDefinitionResponse:
    out: CreateDomainReplicaDefinitionResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainReplicaDefinition") is not None:
        import capo_customer_profiles.types.domain_replica_definition

        out["domain_replica_definition"] = (
            capo_customer_profiles.types.domain_replica_definition.deserialize_json(
                data["DomainReplicaDefinition"]
            )
        )
    else:
        raise DeserializationError(
            "CreateDomainReplicaDefinitionResponse.domain_replica_definition required"
        )
    return out
