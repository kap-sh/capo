"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceProviderConfigurationForServerHost``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.endpoint


class ResourceProviderConfigurationForServerHost(TypedDict, closed=True):
    endpoint: "capo_backup_external.types.endpoint.Endpoint"


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceProviderConfigurationForServerHost) -> dict:
    out: dict = {}
    out["Endpoint"] = value["endpoint"]
    return out


def _deserialize_json(data: dict) -> ResourceProviderConfigurationForServerHost:
    out: ResourceProviderConfigurationForServerHost = {}  # type: ignore[typeddict-item]
    if data.get("Endpoint") is not None:
        out["endpoint"] = data["Endpoint"]
    else:
        out["endpoint"] = ""
    return out
