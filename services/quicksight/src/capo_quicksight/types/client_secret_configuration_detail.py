"""Generated from Smithy shape ``com.amazonaws.quicksight#ClientSecretConfigurationDetail``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError, SerializationError
from capo_quicksight.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_quicksight.types.idp_client_secret_input


class ClientSecretConfigurationDetailIdpMember(TypedDict, closed=True):
    Idp: "capo_quicksight.types.idp_client_secret_input.IdpClientSecretInput"


ClientSecretConfigurationDetail: TypeAlias = (
    ClientSecretConfigurationDetailIdpMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: ClientSecretConfigurationDetail) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ClientSecretConfigurationDetail: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Idp" in value:
        import capo_quicksight.types.idp_client_secret_input

        return {
            "Idp": capo_quicksight.types.idp_client_secret_input.serialize_json(
                value["Idp"]
            )
        }
    else:
        raise SerializationError("ClientSecretConfigurationDetail: no variant present")


def deserialize_json(data: dict) -> ClientSecretConfigurationDetail:
    if data.get("Idp") is not None:
        import capo_quicksight.types.idp_client_secret_input

        return {
            "Idp": capo_quicksight.types.idp_client_secret_input.deserialize_json(
                data["Idp"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ClientSecretConfigurationDetail: no recognized variant key"
        )
