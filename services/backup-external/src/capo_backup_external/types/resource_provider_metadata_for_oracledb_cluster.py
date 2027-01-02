"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceProviderMetadataForOracledbCluster``."""

from typing_extensions import NotRequired, TypedDict


class ResourceProviderMetadataForOracledbCluster(TypedDict, closed=True):
    cluster_node_count: NotRequired["int"]
    """The number of nodes in the Oracle database cluster."""
    database_count: NotRequired["int"]
    """The number of databases on the resource provider."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceProviderMetadataForOracledbCluster:
    out: ResourceProviderMetadataForOracledbCluster = {}  # type: ignore[typeddict-item]
    if data.get("ClusterNodeCount") is not None:
        out["cluster_node_count"] = data["ClusterNodeCount"]
    if data.get("DatabaseCount") is not None:
        out["database_count"] = data["DatabaseCount"]
    return out
