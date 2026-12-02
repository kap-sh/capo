"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#IdentityCenterUpdate``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_credentialbroker_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_credentialbroker_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.identity_center_configuration


class IdentityCenterUpdateAssociateMember(TypedDict, closed=True):
    associate: "capo_credentialbroker_control.types.identity_center_configuration.IdentityCenterConfiguration"


class IdentityCenterUpdateDisassociateMember(TypedDict, closed=True):
    disassociate: "None"


IdentityCenterUpdate: TypeAlias = (
    IdentityCenterUpdateAssociateMember
    | IdentityCenterUpdateDisassociateMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: IdentityCenterUpdate) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IdentityCenterUpdate: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "associate" in value:
        import capo_credentialbroker_control.types.identity_center_configuration

        return {
            "associate": capo_credentialbroker_control.types.identity_center_configuration.serialize_json(
                value["associate"]
            )
        }
    elif "disassociate" in value:
        return {"disassociate": {}}
    else:
        raise SerializationError("IdentityCenterUpdate: no variant present")


def deserialize_json(data: dict) -> IdentityCenterUpdate:
    if data.get("associate") is not None:
        import capo_credentialbroker_control.types.identity_center_configuration

        return {
            "associate": capo_credentialbroker_control.types.identity_center_configuration.deserialize_json(
                data["associate"]
            )
        }
    elif data.get("disassociate") is not None:
        return {"disassociate": None}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("IdentityCenterUpdate: no recognized variant key")
