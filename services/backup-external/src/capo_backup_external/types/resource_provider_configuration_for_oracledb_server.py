"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceProviderConfigurationForOracledbServer``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.endpoint


class ResourceProviderConfigurationForOracledbServer(TypedDict, closed=True):
    endpoint: "capo_backup_external.types.endpoint.Endpoint"


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceProviderConfigurationForOracledbServer) -> dict:
    out: dict = {}
    out["Endpoint"] = value["endpoint"]
    return out


def _deserialize_json(data: dict) -> ResourceProviderConfigurationForOracledbServer:
    out: ResourceProviderConfigurationForOracledbServer = {}  # type: ignore[typeddict-item]
    if data.get("Endpoint") is not None:
        out["endpoint"] = data["Endpoint"]
    else:
        out["endpoint"] = ""
    return out
