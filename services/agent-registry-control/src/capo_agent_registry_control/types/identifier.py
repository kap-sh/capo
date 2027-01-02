"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#Identifier``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_agent_registry_control.errors import DeserializationError, SerializationError
from capo_agent_registry_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_agent_registry_control.types.domain_name


class IdentifierDomainMember(TypedDict, closed=True):
    domain: "capo_agent_registry_control.types.domain_name.DomainName"


Identifier: TypeAlias = IdentifierDomainMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: Identifier) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Identifier: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "domain" in value:
        return {"domain": value["domain"]}
    else:
        raise SerializationError("Identifier: no variant present")


def _deserialize_json(data: dict) -> Identifier:
    if data.get("domain") is not None:
        return {"domain": data["domain"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Identifier: no recognized variant key")
