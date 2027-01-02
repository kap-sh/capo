"""Generated from Smithy shape ``com.amazonaws.qconnect#Configuration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_qconnect.errors import DeserializationError, SerializationError
from capo_qconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_qconnect.types.connect_configuration


class ConfigurationConnectConfigurationMember(TypedDict, closed=True):
    connectConfiguration: (
        "capo_qconnect.types.connect_configuration.ConnectConfiguration"
    )


Configuration: TypeAlias = ConfigurationConnectConfigurationMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: Configuration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Configuration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "connectConfiguration" in value:
        import capo_qconnect.types.connect_configuration

        return {
            "connectConfiguration": capo_qconnect.types.connect_configuration._serialize_json(
                value["connectConfiguration"]
            )
        }
    else:
        raise SerializationError("Configuration: no variant present")


def _deserialize_json(data: dict) -> Configuration:
    if data.get("connectConfiguration") is not None:
        import capo_qconnect.types.connect_configuration

        return {
            "connectConfiguration": capo_qconnect.types.connect_configuration._deserialize_json(
                data["connectConfiguration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Configuration: no recognized variant key")
