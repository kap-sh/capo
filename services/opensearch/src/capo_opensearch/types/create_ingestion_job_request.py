"""Generated from Smithy shape ``com.amazonaws.opensearch#CreateIngestionJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_name
    import capo_opensearch.types.ingestion_index_name
    import capo_opensearch.types.ingestion_job_name
    import capo_opensearch.types.ingestion_job_source
    import capo_opensearch.types.tag_list


class CreateIngestionJobRequest(TypedDict, closed=True):
    domain_name: "capo_opensearch.types.domain_name.DomainName"
    """<p>The name of the domain to ingest data into.</p>"""
    ingestion_job_name: "capo_opensearch.types.ingestion_job_name.IngestionJobName"
    """<p>The name of the ingestion job. The name must be unique within the domain.</p>"""
    index_name: "capo_opensearch.types.ingestion_index_name.IngestionIndexName"
    """<p>The name of the index to ingest documents into.</p>"""
    failure_index_name: NotRequired[
        "capo_opensearch.types.ingestion_index_name.IngestionIndexName"
    ]
    """<p>The name of the index where documents that fail to be ingested are recorded.</p>"""
    source: "capo_opensearch.types.ingestion_job_source.IngestionJobSource"
    """<p>The Amazon S3 source to ingest data from.</p>"""
    tag_list: NotRequired["capo_opensearch.types.tag_list.TagList"]
    """<p>A list of tags to add to the ingestion job upon creation. You can specify up to 50 tags.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateIngestionJobRequest) -> dict:
    out: dict = {}
    out["IngestionJobName"] = value["ingestion_job_name"]
    out["IndexName"] = value["index_name"]
    if "failure_index_name" in value:
        out["FailureIndexName"] = value["failure_index_name"]
    import capo_opensearch.types.ingestion_job_source

    out["Source"] = capo_opensearch.types.ingestion_job_source._serialize_json(
        value["source"]
    )
    if "tag_list" in value:
        import capo_opensearch.types.tag_list

        out["TagList"] = capo_opensearch.types.tag_list._serialize_json(
            value["tag_list"]
        )
    return out
