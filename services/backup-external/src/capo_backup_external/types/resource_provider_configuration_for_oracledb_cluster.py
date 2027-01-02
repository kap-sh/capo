"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceProviderConfigurationForOracledbCluster``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.endpoint


class ResourceProviderConfigurationForOracledbCluster(TypedDict, closed=True):
    alternative_endpoint: NotRequired["capo_backup_external.types.endpoint.Endpoint"]
    """Alternative endpoint used if the SCAN endpoint is not directly reachable."""
    endpoint: "capo_backup_external.types.endpoint.Endpoint"
    """SCAN endpoint used to connect to the cluster."""


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceProviderConfigurationForOracledbCluster) -> dict:
    out: dict = {}
    if "alternative_endpoint" in value:
        out["AlternativeEndpoint"] = value["alternative_endpoint"]
    out["Endpoint"] = value["endpoint"]
    return out


def _deserialize_json(data: dict) -> ResourceProviderConfigurationForOracledbCluster:
    out: ResourceProviderConfigurationForOracledbCluster = {}  # type: ignore[typeddict-item]
    if data.get("AlternativeEndpoint") is not None:
        out["alternative_endpoint"] = data["AlternativeEndpoint"]
    if data.get("Endpoint") is not None:
        out["endpoint"] = data["Endpoint"]
    else:
        out["endpoint"] = ""
    return out
