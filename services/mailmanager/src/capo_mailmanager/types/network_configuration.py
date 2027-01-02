"""Generated from Smithy shape ``com.amazonaws.mailmanager#NetworkConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_mailmanager.errors import DeserializationError, SerializationError
from capo_mailmanager.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mailmanager.types.private_network_configuration
    import capo_mailmanager.types.public_network_configuration


class NetworkConfigurationPublicNetworkConfigurationMember(TypedDict, closed=True):
    PublicNetworkConfiguration: (
        "capo_mailmanager.types.public_network_configuration.PublicNetworkConfiguration"
    )


class NetworkConfigurationPrivateNetworkConfigurationMember(TypedDict, closed=True):
    PrivateNetworkConfiguration: "capo_mailmanager.types.private_network_configuration.PrivateNetworkConfiguration"


NetworkConfiguration: TypeAlias = (
    NetworkConfigurationPublicNetworkConfigurationMember
    | NetworkConfigurationPrivateNetworkConfigurationMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: NetworkConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"NetworkConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "PublicNetworkConfiguration" in value:
        import capo_mailmanager.types.public_network_configuration

        return {
            "PublicNetworkConfiguration": capo_mailmanager.types.public_network_configuration._serialize_aws_json_1_0(
                value["PublicNetworkConfiguration"]
            )
        }
    elif "PrivateNetworkConfiguration" in value:
        import capo_mailmanager.types.private_network_configuration

        return {
            "PrivateNetworkConfiguration": capo_mailmanager.types.private_network_configuration._serialize_aws_json_1_0(
                value["PrivateNetworkConfiguration"]
            )
        }
    else:
        raise SerializationError("NetworkConfiguration: no variant present")


def _deserialize_aws_json_1_0(data: dict) -> NetworkConfiguration:
    if data.get("PublicNetworkConfiguration") is not None:
        import capo_mailmanager.types.public_network_configuration

        return {
            "PublicNetworkConfiguration": capo_mailmanager.types.public_network_configuration._deserialize_aws_json_1_0(
                data["PublicNetworkConfiguration"]
            )
        }
    elif data.get("PrivateNetworkConfiguration") is not None:
        import capo_mailmanager.types.private_network_configuration

        return {
            "PrivateNetworkConfiguration": capo_mailmanager.types.private_network_configuration._deserialize_aws_json_1_0(
                data["PrivateNetworkConfiguration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("NetworkConfiguration: no recognized variant key")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: NetworkConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"NetworkConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "PublicNetworkConfiguration" in value:
        import capo_mailmanager.types.public_network_configuration

        return {
            "PublicNetworkConfiguration": capo_mailmanager.types.public_network_configuration._serialize_cbor(
                value["PublicNetworkConfiguration"]
            )
        }
    elif "PrivateNetworkConfiguration" in value:
        import capo_mailmanager.types.private_network_configuration

        return {
            "PrivateNetworkConfiguration": capo_mailmanager.types.private_network_configuration._serialize_cbor(
                value["PrivateNetworkConfiguration"]
            )
        }
    else:
        raise SerializationError("NetworkConfiguration: no variant present")


def _deserialize_cbor(data: dict) -> NetworkConfiguration:
    if data.get("PublicNetworkConfiguration") is not None:
        import capo_mailmanager.types.public_network_configuration

        return {
            "PublicNetworkConfiguration": capo_mailmanager.types.public_network_configuration._deserialize_cbor(
                data["PublicNetworkConfiguration"]
            )
        }
    elif data.get("PrivateNetworkConfiguration") is not None:
        import capo_mailmanager.types.private_network_configuration

        return {
            "PrivateNetworkConfiguration": capo_mailmanager.types.private_network_configuration._deserialize_cbor(
                data["PrivateNetworkConfiguration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("NetworkConfiguration: no recognized variant key")
