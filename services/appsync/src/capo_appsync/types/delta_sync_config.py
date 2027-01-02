"""Generated from Smithy shape ``com.amazonaws.appsync#DeltaSyncConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.long
    import capo_appsync.types.string


class DeltaSyncConfig(TypedDict, closed=True):
    base_table_ttl: "capo_appsync.types.long.Long"
    """<p>The number of minutes that an Item is stored in the data source.</p>"""
    delta_sync_table_name: NotRequired["capo_appsync.types.string.String"]
    """<p>The Delta Sync table name.</p>"""
    delta_sync_table_ttl: "capo_appsync.types.long.Long"
    """<p>The number of minutes that a Delta Sync log entry is stored in the Delta Sync table.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeltaSyncConfig) -> dict:
    out: dict = {}
    out["baseTableTTL"] = value.get("base_table_ttl", 0)
    if "delta_sync_table_name" in value:
        out["deltaSyncTableName"] = value["delta_sync_table_name"]
    out["deltaSyncTableTTL"] = value.get("delta_sync_table_ttl", 0)
    return out


def _deserialize_json(data: dict) -> DeltaSyncConfig:
    out: DeltaSyncConfig = {}  # type: ignore[typeddict-item]
    if data.get("baseTableTTL") is not None:
        out["base_table_ttl"] = data["baseTableTTL"]
    else:
        out["base_table_ttl"] = 0
    if data.get("deltaSyncTableName") is not None:
        out["delta_sync_table_name"] = data["deltaSyncTableName"]
    if data.get("deltaSyncTableTTL") is not None:
        out["delta_sync_table_ttl"] = data["deltaSyncTableTTL"]
    else:
        out["delta_sync_table_ttl"] = 0
    return out
