"""Generated from Smithy shape ``com.amazonaws.opensearch#CreateIngestionStreamRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_opensearch.errors import DeserializationError

if TYPE_CHECKING:
    import capo_opensearch.types.domain_name
    import capo_opensearch.types.ingestion_index_name
    import capo_opensearch.types.ingestion_role_arn
    import capo_opensearch.types.ingestion_stream_name
    import capo_opensearch.types.ingestion_stream_source
    import capo_opensearch.types.tag_list


class CreateIngestionStreamRequest(TypedDict, closed=True):
    domain_name: "capo_opensearch.types.domain_name.DomainName"
    """<p>The name of the domain to ingest data into.</p>"""
    ingestion_stream_name: (
        "capo_opensearch.types.ingestion_stream_name.IngestionStreamName"
    )
    """<p>The name of the ingestion stream. The name must be unique within the domain.</p>"""
    index_name: "capo_opensearch.types.ingestion_index_name.IngestionIndexName"
    """<p>The name of the index to ingest documents into.</p>"""
    failure_index_name: NotRequired[
        "capo_opensearch.types.ingestion_index_name.IngestionIndexName"
    ]
    """<p>The name of the index where documents that fail to be ingested are recorded.</p>"""
    source: "capo_opensearch.types.ingestion_stream_source.IngestionStreamSource"
    """<p>The Amazon S3 source to ingest data from, including the Amazon SQS queue that receives Amazon S3 event notifications.</p>"""
    role_arn: "capo_opensearch.types.ingestion_role_arn.IngestionRoleArn"
    """<p>The Amazon Resource Name (ARN) of the IAM role that OpenSearch Service assumes to read data from the source. You must use a role that is in the same account as the domain.</p>"""
    tag_list: NotRequired["capo_opensearch.types.tag_list.TagList"]
    """<p>A list of tags to add to the ingestion stream upon creation. You can specify up to 50 tags.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateIngestionStreamRequest) -> dict:
    out: dict = {}
    out["IngestionStreamName"] = value["ingestion_stream_name"]
    out["IndexName"] = value["index_name"]
    if "failure_index_name" in value:
        out["FailureIndexName"] = value["failure_index_name"]
    import capo_opensearch.types.ingestion_stream_source

    out["Source"] = capo_opensearch.types.ingestion_stream_source.serialize_json(
        value["source"]
    )
    out["RoleArn"] = value["role_arn"]
    if "tag_list" in value:
        import capo_opensearch.types.tag_list

        out["TagList"] = capo_opensearch.types.tag_list.serialize_json(
            value["tag_list"]
        )
    return out


def deserialize_json(data: dict) -> CreateIngestionStreamRequest:
    out: CreateIngestionStreamRequest = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    if data.get("IngestionStreamName") is not None:
        out["ingestion_stream_name"] = data["IngestionStreamName"]
    else:
        out["ingestion_stream_name"] = ""
    if data.get("IndexName") is not None:
        out["index_name"] = data["IndexName"]
    else:
        out["index_name"] = ""
    if data.get("FailureIndexName") is not None:
        out["failure_index_name"] = data["FailureIndexName"]
    if data.get("Source") is not None:
        import capo_opensearch.types.ingestion_stream_source

        out["source"] = capo_opensearch.types.ingestion_stream_source.deserialize_json(
            data["Source"]
        )
    else:
        raise DeserializationError("CreateIngestionStreamRequest.source required")
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    else:
        out["role_arn"] = ""
    if data.get("TagList") is not None:
        import capo_opensearch.types.tag_list

        out["tag_list"] = capo_opensearch.types.tag_list.deserialize_json(
            data["TagList"]
        )
    return out
