"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#EncryptionConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_credentialbroker_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_credentialbroker_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.customer_managed_encryption


class EncryptionConfigurationCustomerManagedMember(TypedDict, closed=True):
    customerManaged: "capo_credentialbroker_control.types.customer_managed_encryption.CustomerManagedEncryption"


class EncryptionConfigurationServiceManagedMember(TypedDict, closed=True):
    serviceManaged: "None"


EncryptionConfiguration: TypeAlias = (
    EncryptionConfigurationCustomerManagedMember
    | EncryptionConfigurationServiceManagedMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: EncryptionConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EncryptionConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "customerManaged" in value:
        import capo_credentialbroker_control.types.customer_managed_encryption

        return {
            "customerManaged": capo_credentialbroker_control.types.customer_managed_encryption._serialize_json(
                value["customerManaged"]
            )
        }
    elif "serviceManaged" in value:
        return {"serviceManaged": {}}
    else:
        raise SerializationError("EncryptionConfiguration: no variant present")


def _deserialize_json(data: dict) -> EncryptionConfiguration:
    if data.get("customerManaged") is not None:
        import capo_credentialbroker_control.types.customer_managed_encryption

        return {
            "customerManaged": capo_credentialbroker_control.types.customer_managed_encryption._deserialize_json(
                data["customerManaged"]
            )
        }
    elif data.get("serviceManaged") is not None:
        return {"serviceManaged": None}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("EncryptionConfiguration: no recognized variant key")
