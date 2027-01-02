"""Generated from Smithy shape ``com.amazonaws.glue#TableOptimizerRun``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.compaction_metrics
    import capo_glue.types.compaction_strategy
    import capo_glue.types.message_string
    import capo_glue.types.orphan_file_deletion_metrics
    import capo_glue.types.retention_metrics
    import capo_glue.types.run_metrics
    import capo_glue.types.table_optimizer_event_type
    import capo_glue.types.table_optimizer_run_timestamp


class TableOptimizerRun(TypedDict, closed=True):
    event_type: NotRequired[
        "capo_glue.types.table_optimizer_event_type.TableOptimizerEventType"
    ]
    """<p>An event type representing the status of the table optimizer run.</p>"""
    start_timestamp: NotRequired[
        "capo_glue.types.table_optimizer_run_timestamp.TableOptimizerRunTimestamp"
    ]
    """<p>Represents the epoch timestamp at which the compaction job was started within Lake Formation.</p>"""
    end_timestamp: NotRequired[
        "capo_glue.types.table_optimizer_run_timestamp.TableOptimizerRunTimestamp"
    ]
    """<p>Represents the epoch timestamp at which the compaction job ended.</p>"""
    metrics: NotRequired["capo_glue.types.run_metrics.RunMetrics"]
    """<p>A <code>RunMetrics</code> object containing metrics for the optimizer run.</p> <p>This member is deprecated. See the individual metric members for compaction, retention, and orphan file deletion.</p>"""
    error: NotRequired["capo_glue.types.message_string.MessageString"]
    """<p>An error that occured during the optimizer run.</p>"""
    compaction_metrics: NotRequired[
        "capo_glue.types.compaction_metrics.CompactionMetrics"
    ]
    """<p>A <code>CompactionMetrics</code> object containing metrics for the optimizer run.</p>"""
    compaction_strategy: NotRequired[
        "capo_glue.types.compaction_strategy.CompactionStrategy"
    ]
    """<p>The strategy used for the compaction run. Indicates which algorithm was applied to determine how files were selected and combined during the compaction process. Valid values are:</p> <ul> <li> <p> <code>binpack</code>: Combines small files into larger files, typically targeting sizes over 100MB, while applying any pending deletes. This is the recommended compaction strategy for most use cases. </p> </li> <li> <p> <code>sort</code>: Organizes data based on specified columns which are sorted hierarchically during compaction, improving query performance for filtered operations. This strategy is recommended when your queries frequently filter on specific columns. To use this strategy, you must first define a sort order in your Iceberg table properties using the <code>sort_order</code> table property.</p> </li> <li> <p> <code>z-order</code>: Optimizes data organization by blending multiple attributes into a single scalar value that can be used for sorting, allowing efficient querying across multiple dimensions. This strategy is recommended when you need to query data across multiple dimensions simultaneously. To use this strategy, you must first define a sort order in your Iceberg table properties using the <code>sort_order</code> table property. </p> </li> </ul>"""
    retention_metrics: NotRequired["capo_glue.types.retention_metrics.RetentionMetrics"]
    """<p>A <code>RetentionMetrics</code> object containing metrics for the optimizer run.</p>"""
    orphan_file_deletion_metrics: NotRequired[
        "capo_glue.types.orphan_file_deletion_metrics.OrphanFileDeletionMetrics"
    ]
    """<p>An <code>OrphanFileDeletionMetrics</code> object containing metrics for the optimizer run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TableOptimizerRun:
    out: TableOptimizerRun = {}  # type: ignore[typeddict-item]
    if data.get("eventType") is not None:
        import capo_glue.types.table_optimizer_event_type

        out["event_type"] = (
            capo_glue.types.table_optimizer_event_type._deserialize_aws_json_1_1(
                data["eventType"]
            )
        )
    if data.get("startTimestamp") is not None:
        import capo_glue.types.table_optimizer_run_timestamp

        out["start_timestamp"] = (
            capo_glue.types.table_optimizer_run_timestamp._deserialize_aws_json_1_1(
                data["startTimestamp"]
            )
        )
    if data.get("endTimestamp") is not None:
        import capo_glue.types.table_optimizer_run_timestamp

        out["end_timestamp"] = (
            capo_glue.types.table_optimizer_run_timestamp._deserialize_aws_json_1_1(
                data["endTimestamp"]
            )
        )
    if data.get("metrics") is not None:
        import capo_glue.types.run_metrics

        out["metrics"] = capo_glue.types.run_metrics._deserialize_aws_json_1_1(
            data["metrics"]
        )
    if data.get("error") is not None:
        out["error"] = data["error"]
    if data.get("compactionMetrics") is not None:
        import capo_glue.types.compaction_metrics

        out["compaction_metrics"] = (
            capo_glue.types.compaction_metrics._deserialize_aws_json_1_1(
                data["compactionMetrics"]
            )
        )
    if data.get("compactionStrategy") is not None:
        import capo_glue.types.compaction_strategy

        out["compaction_strategy"] = (
            capo_glue.types.compaction_strategy._deserialize_aws_json_1_1(
                data["compactionStrategy"]
            )
        )
    if data.get("retentionMetrics") is not None:
        import capo_glue.types.retention_metrics

        out["retention_metrics"] = (
            capo_glue.types.retention_metrics._deserialize_aws_json_1_1(
                data["retentionMetrics"]
            )
        )
    if data.get("orphanFileDeletionMetrics") is not None:
        import capo_glue.types.orphan_file_deletion_metrics

        out["orphan_file_deletion_metrics"] = (
            capo_glue.types.orphan_file_deletion_metrics._deserialize_aws_json_1_1(
                data["orphanFileDeletionMetrics"]
            )
        )
    return out
