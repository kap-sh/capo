"""Generated from Smithy shape ``com.amazonaws.braket#ExperimentalCapabilities``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_braket.errors import DeserializationError, SerializationError
from capo_braket.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_braket.types.experimental_capabilities_enablement_type


class ExperimentalCapabilitiesEnabledMember(TypedDict, closed=True):
    enabled: "capo_braket.types.experimental_capabilities_enablement_type.ExperimentalCapabilitiesEnablementType"


ExperimentalCapabilities: TypeAlias = (
    ExperimentalCapabilitiesEnabledMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ExperimentalCapabilities) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ExperimentalCapabilities: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "enabled" in value:
        return {"enabled": value["enabled"]}
    else:
        raise SerializationError("ExperimentalCapabilities: no variant present")


def _deserialize_json(data: dict) -> ExperimentalCapabilities:
    if data.get("enabled") is not None:
        return {"enabled": data["enabled"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ExperimentalCapabilities: no recognized variant key"
        )
