"""Generated from Smithy shape ``com.amazonaws.qconnect#DestinationTypeConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_qconnect.errors import DeserializationError, SerializationError
from capo_qconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_qconnect.types.context_data_destination_configuration


class DestinationTypeConfigurationContextDataMember(TypedDict, closed=True):
    contextData: "capo_qconnect.types.context_data_destination_configuration.ContextDataDestinationConfiguration"


DestinationTypeConfiguration: TypeAlias = (
    DestinationTypeConfigurationContextDataMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: DestinationTypeConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"DestinationTypeConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "contextData" in value:
        import capo_qconnect.types.context_data_destination_configuration

        return {
            "contextData": capo_qconnect.types.context_data_destination_configuration._serialize_json(
                value["contextData"]
            )
        }
    else:
        raise SerializationError("DestinationTypeConfiguration: no variant present")


def _deserialize_json(data: dict) -> DestinationTypeConfiguration:
    if data.get("contextData") is not None:
        import capo_qconnect.types.context_data_destination_configuration

        return {
            "contextData": capo_qconnect.types.context_data_destination_configuration._deserialize_json(
                data["contextData"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "DestinationTypeConfiguration: no recognized variant key"
        )


def _redact_sensitive(value: DestinationTypeConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "contextData" in value:
        import capo_qconnect.types.context_data_destination_configuration

        out["contextData"] = (
            capo_qconnect.types.context_data_destination_configuration._redact_sensitive(
                value["contextData"]
            )
        )
    return out
