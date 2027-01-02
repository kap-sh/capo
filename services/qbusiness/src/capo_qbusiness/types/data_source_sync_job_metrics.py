"""Generated from Smithy shape ``com.amazonaws.qbusiness#DataSourceSyncJobMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.metric_value


class DataSourceSyncJobMetrics(TypedDict, closed=True):
    documents_added: NotRequired["capo_qbusiness.types.metric_value.MetricValue"]
    """<p>The current count of documents added from the data source during the data source sync.</p>"""
    documents_modified: NotRequired["capo_qbusiness.types.metric_value.MetricValue"]
    """<p>The current count of documents modified in the data source during the data source sync.</p>"""
    documents_deleted: NotRequired["capo_qbusiness.types.metric_value.MetricValue"]
    """<p>The current count of documents deleted from the data source during the data source sync.</p>"""
    documents_failed: NotRequired["capo_qbusiness.types.metric_value.MetricValue"]
    """<p>The current count of documents that failed to sync from the data source during the data source sync.</p>"""
    documents_scanned: NotRequired["capo_qbusiness.types.metric_value.MetricValue"]
    """<p>The current count of documents crawled by the ongoing sync job in the data source.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataSourceSyncJobMetrics:
    out: DataSourceSyncJobMetrics = {}  # type: ignore[typeddict-item]
    if data.get("documentsAdded") is not None:
        out["documents_added"] = data["documentsAdded"]
    if data.get("documentsModified") is not None:
        out["documents_modified"] = data["documentsModified"]
    if data.get("documentsDeleted") is not None:
        out["documents_deleted"] = data["documentsDeleted"]
    if data.get("documentsFailed") is not None:
        out["documents_failed"] = data["documentsFailed"]
    if data.get("documentsScanned") is not None:
        out["documents_scanned"] = data["documentsScanned"]
    return out
