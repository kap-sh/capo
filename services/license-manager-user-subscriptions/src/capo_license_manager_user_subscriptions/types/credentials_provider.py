"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#CredentialsProvider``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_license_manager_user_subscriptions.errors import (
    DeserializationError,
    SerializationError,
)
from capo_license_manager_user_subscriptions.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.secrets_manager_credentials_provider


class CredentialsProviderSecretsManagerCredentialsProviderMember(
    TypedDict, closed=True
):
    SecretsManagerCredentialsProvider: "capo_license_manager_user_subscriptions.types.secrets_manager_credentials_provider.SecretsManagerCredentialsProvider"


CredentialsProvider: TypeAlias = (
    CredentialsProviderSecretsManagerCredentialsProviderMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CredentialsProvider) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CredentialsProvider: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "SecretsManagerCredentialsProvider" in value:
        import capo_license_manager_user_subscriptions.types.secrets_manager_credentials_provider

        return {
            "SecretsManagerCredentialsProvider": capo_license_manager_user_subscriptions.types.secrets_manager_credentials_provider._serialize_json(
                value["SecretsManagerCredentialsProvider"]
            )
        }
    else:
        raise SerializationError("CredentialsProvider: no variant present")


def _deserialize_json(data: dict) -> CredentialsProvider:
    if data.get("SecretsManagerCredentialsProvider") is not None:
        import capo_license_manager_user_subscriptions.types.secrets_manager_credentials_provider

        return {
            "SecretsManagerCredentialsProvider": capo_license_manager_user_subscriptions.types.secrets_manager_credentials_provider._deserialize_json(
                data["SecretsManagerCredentialsProvider"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("CredentialsProvider: no recognized variant key")
