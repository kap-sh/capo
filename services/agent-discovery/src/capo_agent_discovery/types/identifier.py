"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#Identifier``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_agent_discovery.errors import DeserializationError, SerializationError
from capo_agent_discovery.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_agent_discovery.types.domain_name
    import capo_agent_discovery.types.identifier_uri


class IdentifierDomainMember(TypedDict, closed=True):
    domain: "capo_agent_discovery.types.domain_name.DomainName"


class IdentifierUriMember(TypedDict, closed=True):
    uri: "capo_agent_discovery.types.identifier_uri.identifierUri"


Identifier: TypeAlias = (
    IdentifierDomainMember | IdentifierUriMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: Identifier) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Identifier: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "domain" in value:
        return {"domain": value["domain"]}
    elif "uri" in value:
        return {"uri": value["uri"]}
    else:
        raise SerializationError("Identifier: no variant present")


def deserialize_json(data: dict) -> Identifier:
    if data.get("domain") is not None:
        return {"domain": data["domain"]}
    elif data.get("uri") is not None:
        return {"uri": data["uri"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Identifier: no recognized variant key")
