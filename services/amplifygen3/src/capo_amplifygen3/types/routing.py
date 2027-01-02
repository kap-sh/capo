"""Generated from Smithy shape ``com.amazonaws.amplifygen3#Routing``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_amplifygen3.errors import DeserializationError, SerializationError
from capo_amplifygen3.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_amplifygen3.types.alias_routing
    import capo_amplifygen3.types.redirect_routing


class RoutingAliasMember(TypedDict, closed=True):
    alias: "capo_amplifygen3.types.alias_routing.AliasRouting"


class RoutingRedirectMember(TypedDict, closed=True):
    redirect: "capo_amplifygen3.types.redirect_routing.RedirectRouting"


Routing: TypeAlias = RoutingAliasMember | RoutingRedirectMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: Routing) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Routing: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "alias" in value:
        import capo_amplifygen3.types.alias_routing

        return {
            "alias": capo_amplifygen3.types.alias_routing._serialize_json(
                value["alias"]
            )
        }
    elif "redirect" in value:
        import capo_amplifygen3.types.redirect_routing

        return {
            "redirect": capo_amplifygen3.types.redirect_routing._serialize_json(
                value["redirect"]
            )
        }
    else:
        raise SerializationError("Routing: no variant present")


def _deserialize_json(data: dict) -> Routing:
    if data.get("alias") is not None:
        import capo_amplifygen3.types.alias_routing

        return {
            "alias": capo_amplifygen3.types.alias_routing._deserialize_json(
                data["alias"]
            )
        }
    elif data.get("redirect") is not None:
        import capo_amplifygen3.types.redirect_routing

        return {
            "redirect": capo_amplifygen3.types.redirect_routing._deserialize_json(
                data["redirect"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Routing: no recognized variant key")
