"""Generated from Smithy shape ``com.amazonaws.quicksight#ClientSecretConfigurationDetail``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_quicksight.errors import SerializationError
from capo_quicksight.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_quicksight.types.idp_client_secret_input


class ClientSecretConfigurationDetailIdpMember(TypedDict, closed=True):
    Idp: "capo_quicksight.types.idp_client_secret_input.IdpClientSecretInput"


ClientSecretConfigurationDetail: TypeAlias = (
    ClientSecretConfigurationDetailIdpMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ClientSecretConfigurationDetail) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ClientSecretConfigurationDetail: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Idp" in value:
        import capo_quicksight.types.idp_client_secret_input

        return {
            "Idp": capo_quicksight.types.idp_client_secret_input._serialize_json(
                value["Idp"]
            )
        }
    else:
        raise SerializationError("ClientSecretConfigurationDetail: no variant present")
