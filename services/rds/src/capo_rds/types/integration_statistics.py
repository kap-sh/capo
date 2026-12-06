"""Generated from Smithy shape ``com.amazonaws.rds#IntegrationStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.long_optional


class IntegrationStatistics(TypedDict, closed=True):
    replication_lag_milliseconds: NotRequired[
        "capo_rds.types.long_optional.LongOptional"
    ]
    """<p>The replication lag, in milliseconds, between the source and the Amazon S3 Tables target.</p>"""
    tables_replicating: NotRequired["capo_rds.types.long_optional.LongOptional"]
    """<p>The number of tables that the integration is currently replicating.</p>"""
    tables_errored: NotRequired["capo_rds.types.long_optional.LongOptional"]
    """<p>The number of tables that are in an error state.</p>"""
    tables_dropped: NotRequired["capo_rds.types.long_optional.LongOptional"]
    """<p>The number of tables that the integration has dropped from replication.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: IntegrationStatistics, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "replication_lag_milliseconds" in value:
        pairs.append(
            (
                f"{key_prefix}ReplicationLagMilliseconds",
                str(value["replication_lag_milliseconds"]),
            )
        )
    if "tables_replicating" in value:
        pairs.append(
            (f"{key_prefix}TablesReplicating", str(value["tables_replicating"]))
        )
    if "tables_errored" in value:
        pairs.append((f"{key_prefix}TablesErrored", str(value["tables_errored"])))
    if "tables_dropped" in value:
        pairs.append((f"{key_prefix}TablesDropped", str(value["tables_dropped"])))


def deserialize_query(el: Element) -> IntegrationStatistics:
    out: IntegrationStatistics = {}  # type: ignore[typeddict-item]
    child_replication_lag_milliseconds = el.find("ReplicationLagMilliseconds")
    if child_replication_lag_milliseconds is not None:
        out["replication_lag_milliseconds"] = int(
            child_replication_lag_milliseconds.text or ""
        )
    child_tables_replicating = el.find("TablesReplicating")
    if child_tables_replicating is not None:
        out["tables_replicating"] = int(child_tables_replicating.text or "")
    child_tables_errored = el.find("TablesErrored")
    if child_tables_errored is not None:
        out["tables_errored"] = int(child_tables_errored.text or "")
    child_tables_dropped = el.find("TablesDropped")
    if child_tables_dropped is not None:
        out["tables_dropped"] = int(child_tables_dropped.text or "")
    return out
