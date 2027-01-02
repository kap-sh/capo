"""Generated from Smithy shape ``com.amazonaws.odb#DbIormConfig``."""

from typing_extensions import NotRequired, TypedDict


class DbIormConfig(TypedDict, closed=True):
    db_name: NotRequired["str"]
    """<p>The database name. For the default DbPlan, the dbName is <code>default</code>.</p>"""
    flash_cache_limit: NotRequired["str"]
    """<p>The flash cache limit for this database. This value is internally configured based on the share value assigned to the database.</p>"""
    share: NotRequired["int"]
    """<p>The relative priority of this database.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DbIormConfig:
    out: DbIormConfig = {}  # type: ignore[typeddict-item]
    if data.get("dbName") is not None:
        out["db_name"] = data["dbName"]
    if data.get("flashCacheLimit") is not None:
        out["flash_cache_limit"] = data["flashCacheLimit"]
    if data.get("share") is not None:
        out["share"] = data["share"]
    return out
