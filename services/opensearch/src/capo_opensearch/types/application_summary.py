"""Generated from Smithy shape ``com.amazonaws.opensearch#ApplicationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.application_name
    import capo_opensearch.types.application_status
    import capo_opensearch.types.arn
    import capo_opensearch.types.id
    import capo_opensearch.types.string
    import capo_opensearch.types.timestamp


class ApplicationSummary(TypedDict, closed=True):
    id: NotRequired["capo_opensearch.types.id.Id"]
    """<p>The unique identifier of an OpenSearch application.</p>"""
    arn: NotRequired["capo_opensearch.types.arn.ARN"]
    name: NotRequired["capo_opensearch.types.application_name.ApplicationName"]
    """<p>The name of an OpenSearch application.</p>"""
    endpoint: NotRequired["capo_opensearch.types.string.String"]
    """<p>The endpoint URL of an OpenSearch application.</p>"""
    status: NotRequired["capo_opensearch.types.application_status.ApplicationStatus"]
    """<p>The current status of an OpenSearch application. Possible values: <code>CREATING</code>, <code>UPDATING</code>, <code>DELETING</code>, <code>FAILED</code>, <code>ACTIVE</code>, and <code>DELETED</code>.</p>"""
    created_at: NotRequired["capo_opensearch.types.timestamp.Timestamp"]
    """<p>The timestamp when an OpenSearch application was created.</p>"""
    last_updated_at: NotRequired["capo_opensearch.types.timestamp.Timestamp"]
    """<p>The timestamp of the last update to an OpenSearch application.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApplicationSummary:
    out: ApplicationSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("endpoint") is not None:
        out["endpoint"] = data["endpoint"]
    if data.get("status") is not None:
        import capo_opensearch.types.application_status

        out["status"] = capo_opensearch.types.application_status._deserialize_json(
            data["status"]
        )
    if data.get("createdAt") is not None:
        import capo_opensearch.types.timestamp

        out["created_at"] = capo_opensearch.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("lastUpdatedAt") is not None:
        import capo_opensearch.types.timestamp

        out["last_updated_at"] = capo_opensearch.types.timestamp._deserialize_json(
            data["lastUpdatedAt"]
        )
    return out
