"""Generated from Smithy shape ``com.amazonaws.medialive#MultiplexProgramServiceDescriptor``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string_max256


class MultiplexProgramServiceDescriptor(TypedDict, closed=True):
    provider_name: NotRequired["capo_medialive.types.__string_max256.__stringMax256"]
    """Name of the provider."""
    service_name: NotRequired["capo_medialive.types.__string_max256.__stringMax256"]
    """Name of the service."""


# --- restJson1 ser/de ---
def _serialize_json(value: MultiplexProgramServiceDescriptor) -> dict:
    out: dict = {}
    if "provider_name" in value:
        out["providerName"] = value["provider_name"]
    if "service_name" in value:
        out["serviceName"] = value["service_name"]
    return out


def _deserialize_json(data: dict) -> MultiplexProgramServiceDescriptor:
    out: MultiplexProgramServiceDescriptor = {}  # type: ignore[typeddict-item]
    if data.get("providerName") is not None:
        out["provider_name"] = data["providerName"]
    if data.get("serviceName") is not None:
        out["service_name"] = data["serviceName"]
    return out
