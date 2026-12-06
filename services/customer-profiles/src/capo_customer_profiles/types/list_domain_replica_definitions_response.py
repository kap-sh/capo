"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListDomainReplicaDefinitionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.domain_replica_definition_list
    import capo_customer_profiles.types.token


class ListDomainReplicaDefinitionsResponse(TypedDict, closed=True):
    domain_replica_definitions: "capo_customer_profiles.types.domain_replica_definition_list.DomainReplicaDefinitionList"
    """<p>The replica definitions of the domain.</p>"""
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListDomainReplicaDefinitionsResponse) -> dict:
    out: dict = {}
    import capo_customer_profiles.types.domain_replica_definition_list

    out["DomainReplicaDefinitions"] = (
        capo_customer_profiles.types.domain_replica_definition_list.serialize_json(
            value["domain_replica_definitions"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListDomainReplicaDefinitionsResponse:
    out: ListDomainReplicaDefinitionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainReplicaDefinitions") is not None:
        import capo_customer_profiles.types.domain_replica_definition_list

        out["domain_replica_definitions"] = (
            capo_customer_profiles.types.domain_replica_definition_list.deserialize_json(
                data["DomainReplicaDefinitions"]
            )
        )
    else:
        out["domain_replica_definitions"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
