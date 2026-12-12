"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionStreamDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_arn
    import capo_opensearch.types.domain_name
    import capo_opensearch.types.ingestion_index_name
    import capo_opensearch.types.ingestion_issues
    import capo_opensearch.types.ingestion_role_arn
    import capo_opensearch.types.ingestion_state
    import capo_opensearch.types.ingestion_statistics
    import capo_opensearch.types.ingestion_stream_arn
    import capo_opensearch.types.ingestion_stream_id
    import capo_opensearch.types.ingestion_stream_name
    import capo_opensearch.types.ingestion_stream_source
    import capo_opensearch.types.ingestion_stream_status
    import capo_opensearch.types.timestamp


class IngestionStreamDetail(TypedDict, closed=True):
    ingestion_stream_id: NotRequired[
        "capo_opensearch.types.ingestion_stream_id.IngestionStreamId"
    ]
    """<p>The unique identifier of the ingestion stream.</p>"""
    arn: NotRequired["capo_opensearch.types.ingestion_stream_arn.IngestionStreamArn"]
    """<p>The Amazon Resource Name (ARN) of the ingestion stream.</p>"""
    domain_arn: NotRequired["capo_opensearch.types.domain_arn.DomainArn"]
    """<p>The Amazon Resource Name (ARN) of the domain that the ingestion stream belongs to.</p>"""
    domain_name: NotRequired["capo_opensearch.types.domain_name.DomainName"]
    """<p>The name of the domain that the ingestion stream belongs to.</p>"""
    ingestion_stream_name: NotRequired[
        "capo_opensearch.types.ingestion_stream_name.IngestionStreamName"
    ]
    """<p>The name of the ingestion stream.</p>"""
    index_name: NotRequired[
        "capo_opensearch.types.ingestion_index_name.IngestionIndexName"
    ]
    """<p>The name of the index that documents are ingested into.</p>"""
    failure_index_name: NotRequired[
        "capo_opensearch.types.ingestion_index_name.IngestionIndexName"
    ]
    """<p>The name of the index where documents that fail to be ingested are recorded.</p>"""
    source: NotRequired[
        "capo_opensearch.types.ingestion_stream_source.IngestionStreamSource"
    ]
    """<p>The Amazon S3 source that the ingestion stream ingests data from.</p>"""
    role_arn: NotRequired["capo_opensearch.types.ingestion_role_arn.IngestionRoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role that OpenSearch Service assumes to read data from the source.</p>"""
    status: NotRequired[
        "capo_opensearch.types.ingestion_stream_status.IngestionStreamStatus"
    ]
    """<p>The current lifecycle status of the ingestion stream can be one of the following values:</p> <ul> <li> <p> <code>CREATING</code> - The ingestion stream is being created.</p> </li> <li> <p> <code>ACTIVE</code> - The ingestion stream is running.</p> </li> <li> <p> <code>DELETING</code> - The ingestion stream is being deleted.</p> </li> <li> <p> <code>DELETED</code> - The ingestion stream was deleted.</p> </li> <li> <p> <code>CREATE_FAILED</code> - The ingestion stream could not be created.</p> </li> <li> <p> <code>DELETE_FAILED</code> - The ingestion stream could not be deleted.</p> </li> </ul>"""
    created_at: NotRequired["capo_opensearch.types.timestamp.Timestamp"]
    """<p>The date and time when the ingestion stream was created.</p>"""
    updated_at: NotRequired["capo_opensearch.types.timestamp.Timestamp"]
    """<p>The date and time when the ingestion stream was last updated.</p>"""
    state: NotRequired["capo_opensearch.types.ingestion_state.IngestionState"]
    """<p>The current processing state of the ingestion stream can be one of the following values:</p> <ul> <li> <p> <code>STARTING</code> - The ingestion stream is preparing to process the source.</p> </li> <li> <p> <code>SCANNING</code> - The ingestion stream is scanning existing objects in a bucket that has <code>InitialScan</code> enabled.</p> </li> <li> <p> <code>INGESTION_IN_PROGRESS</code> - The ingestion stream is indexing documents.</p> </li> <li> <p> <code>INGESTION_COMPLETE</code> - The ingestion stream finished indexing all objects received so far.</p> </li> <li> <p> <code>STOPPED</code> - Processing stopped, for example because the stream was deleted.</p> </li> <li> <p> <code>FAILED</code> - Processing stopped because of an error.</p> </li> </ul>"""
    statistics: NotRequired[
        "capo_opensearch.types.ingestion_statistics.IngestionStatistics"
    ]
    """<p>Processing statistics for the ingestion stream, such as the number of Amazon S3 objects discovered, ingested, and failed.</p>"""
    failure_reasons: NotRequired[
        "capo_opensearch.types.ingestion_issues.IngestionIssues"
    ]
    """<p>The reasons that the ingestion stream reached a terminal failure state, if applicable.</p>"""
    active_alerts: NotRequired["capo_opensearch.types.ingestion_issues.IngestionIssues"]
    """<p>Active alerts about operational issues that currently affect the ingestion stream. Alerts are cleared when the issue is resolved.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: IngestionStreamDetail) -> dict:
    out: dict = {}
    if "ingestion_stream_id" in value:
        out["IngestionStreamId"] = value["ingestion_stream_id"]
    if "arn" in value:
        out["Arn"] = value["arn"]
    if "domain_arn" in value:
        out["DomainArn"] = value["domain_arn"]
    if "domain_name" in value:
        out["DomainName"] = value["domain_name"]
    if "ingestion_stream_name" in value:
        out["IngestionStreamName"] = value["ingestion_stream_name"]
    if "index_name" in value:
        out["IndexName"] = value["index_name"]
    if "failure_index_name" in value:
        out["FailureIndexName"] = value["failure_index_name"]
    if "source" in value:
        import capo_opensearch.types.ingestion_stream_source

        out["Source"] = capo_opensearch.types.ingestion_stream_source.serialize_json(
            value["source"]
        )
    if "role_arn" in value:
        out["RoleArn"] = value["role_arn"]
    if "status" in value:
        import capo_opensearch.types.ingestion_stream_status

        out["Status"] = capo_opensearch.types.ingestion_stream_status.serialize_json(
            value["status"]
        )
    if "created_at" in value:
        import capo_opensearch.types.timestamp

        out["CreatedAt"] = capo_opensearch.types.timestamp.serialize_json(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_opensearch.types.timestamp

        out["UpdatedAt"] = capo_opensearch.types.timestamp.serialize_json(
            value["updated_at"]
        )
    if "state" in value:
        import capo_opensearch.types.ingestion_state

        out["State"] = capo_opensearch.types.ingestion_state.serialize_json(
            value["state"]
        )
    if "statistics" in value:
        import capo_opensearch.types.ingestion_statistics

        out["Statistics"] = capo_opensearch.types.ingestion_statistics.serialize_json(
            value["statistics"]
        )
    if "failure_reasons" in value:
        import capo_opensearch.types.ingestion_issues

        out["FailureReasons"] = capo_opensearch.types.ingestion_issues.serialize_json(
            value["failure_reasons"]
        )
    if "active_alerts" in value:
        import capo_opensearch.types.ingestion_issues

        out["ActiveAlerts"] = capo_opensearch.types.ingestion_issues.serialize_json(
            value["active_alerts"]
        )
    return out


def deserialize_json(data: dict) -> IngestionStreamDetail:
    out: IngestionStreamDetail = {}  # type: ignore[typeddict-item]
    if data.get("IngestionStreamId") is not None:
        out["ingestion_stream_id"] = data["IngestionStreamId"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("DomainArn") is not None:
        out["domain_arn"] = data["DomainArn"]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("IngestionStreamName") is not None:
        out["ingestion_stream_name"] = data["IngestionStreamName"]
    if data.get("IndexName") is not None:
        out["index_name"] = data["IndexName"]
    if data.get("FailureIndexName") is not None:
        out["failure_index_name"] = data["FailureIndexName"]
    if data.get("Source") is not None:
        import capo_opensearch.types.ingestion_stream_source

        out["source"] = capo_opensearch.types.ingestion_stream_source.deserialize_json(
            data["Source"]
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("Status") is not None:
        import capo_opensearch.types.ingestion_stream_status

        out["status"] = capo_opensearch.types.ingestion_stream_status.deserialize_json(
            data["Status"]
        )
    if data.get("CreatedAt") is not None:
        import capo_opensearch.types.timestamp

        out["created_at"] = capo_opensearch.types.timestamp.deserialize_json(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_opensearch.types.timestamp

        out["updated_at"] = capo_opensearch.types.timestamp.deserialize_json(
            data["UpdatedAt"]
        )
    if data.get("State") is not None:
        import capo_opensearch.types.ingestion_state

        out["state"] = capo_opensearch.types.ingestion_state.deserialize_json(
            data["State"]
        )
    if data.get("Statistics") is not None:
        import capo_opensearch.types.ingestion_statistics

        out["statistics"] = capo_opensearch.types.ingestion_statistics.deserialize_json(
            data["Statistics"]
        )
    if data.get("FailureReasons") is not None:
        import capo_opensearch.types.ingestion_issues

        out["failure_reasons"] = (
            capo_opensearch.types.ingestion_issues.deserialize_json(
                data["FailureReasons"]
            )
        )
    if data.get("ActiveAlerts") is not None:
        import capo_opensearch.types.ingestion_issues

        out["active_alerts"] = capo_opensearch.types.ingestion_issues.deserialize_json(
            data["ActiveAlerts"]
        )
    return out
