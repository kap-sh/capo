"""Generated from Smithy shape ``com.amazonaws.timestreaminfluxdb#ClusterConfiguration``."""

from typing_extensions import NotRequired, TypedDict


class ClusterConfiguration(TypedDict, closed=True):
    ingest_query_instances: NotRequired["int"]
    """<p>The number of instances in the DbCluster which can both ingest and query.</p>"""
    query_only_instances: NotRequired["int"]
    """<p>The number of instances in the DbCluster which can only query.</p>"""
    dedicated_compactor: NotRequired["bool"]
    """<p>Indicates if the compactor instance is a standalone instance or not.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ClusterConfiguration:
    out: ClusterConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ingestQueryInstances") is not None:
        out["ingest_query_instances"] = data["ingestQueryInstances"]
    if data.get("queryOnlyInstances") is not None:
        out["query_only_instances"] = data["queryOnlyInstances"]
    if data.get("dedicatedCompactor") is not None:
        out["dedicated_compactor"] = data["dedicatedCompactor"]
    return out
