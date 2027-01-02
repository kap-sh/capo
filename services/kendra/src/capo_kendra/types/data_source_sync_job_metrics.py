"""Generated from Smithy shape ``com.amazonaws.kendra#DataSourceSyncJobMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.metric_value


class DataSourceSyncJobMetrics(TypedDict, closed=True):
    documents_added: NotRequired["capo_kendra.types.metric_value.MetricValue"]
    """<p>The number of documents added from the data source up to now in the data source sync.</p>"""
    documents_modified: NotRequired["capo_kendra.types.metric_value.MetricValue"]
    """<p>The number of documents modified in the data source up to now in the data source sync run.</p>"""
    documents_deleted: NotRequired["capo_kendra.types.metric_value.MetricValue"]
    """<p>The number of documents deleted from the data source up to now in the data source sync run.</p>"""
    documents_failed: NotRequired["capo_kendra.types.metric_value.MetricValue"]
    """<p>The number of documents that failed to sync from the data source up to now in the data source sync run.</p>"""
    documents_scanned: NotRequired["capo_kendra.types.metric_value.MetricValue"]
    """<p>The current number of documents crawled by the current sync job in the data source.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DataSourceSyncJobMetrics:
    out: DataSourceSyncJobMetrics = {}  # type: ignore[typeddict-item]
    if data.get("DocumentsAdded") is not None:
        out["documents_added"] = data["DocumentsAdded"]
    if data.get("DocumentsModified") is not None:
        out["documents_modified"] = data["DocumentsModified"]
    if data.get("DocumentsDeleted") is not None:
        out["documents_deleted"] = data["DocumentsDeleted"]
    if data.get("DocumentsFailed") is not None:
        out["documents_failed"] = data["DocumentsFailed"]
    if data.get("DocumentsScanned") is not None:
        out["documents_scanned"] = data["DocumentsScanned"]
    return out
