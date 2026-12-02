"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ProviderEncryptionConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_credentialbroker_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_credentialbroker_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.customer_managed_encryption


class ProviderEncryptionConfigurationCustomerManagedMember(TypedDict, closed=True):
    customerManaged: "capo_credentialbroker_control.types.customer_managed_encryption.CustomerManagedEncryption"


class ProviderEncryptionConfigurationInheritFromPoolMember(TypedDict, closed=True):
    inheritFromPool: "None"


ProviderEncryptionConfiguration: TypeAlias = (
    ProviderEncryptionConfigurationCustomerManagedMember
    | ProviderEncryptionConfigurationInheritFromPoolMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: ProviderEncryptionConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ProviderEncryptionConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "customerManaged" in value:
        import capo_credentialbroker_control.types.customer_managed_encryption

        return {
            "customerManaged": capo_credentialbroker_control.types.customer_managed_encryption.serialize_json(
                value["customerManaged"]
            )
        }
    elif "inheritFromPool" in value:
        return {"inheritFromPool": {}}
    else:
        raise SerializationError("ProviderEncryptionConfiguration: no variant present")


def deserialize_json(data: dict) -> ProviderEncryptionConfiguration:
    if data.get("customerManaged") is not None:
        import capo_credentialbroker_control.types.customer_managed_encryption

        return {
            "customerManaged": capo_credentialbroker_control.types.customer_managed_encryption.deserialize_json(
                data["customerManaged"]
            )
        }
    elif data.get("inheritFromPool") is not None:
        return {"inheritFromPool": None}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ProviderEncryptionConfiguration: no recognized variant key"
        )
