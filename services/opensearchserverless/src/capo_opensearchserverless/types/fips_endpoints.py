"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#FipsEndpoints``."""

from typing_extensions import NotRequired, TypedDict


class FipsEndpoints(TypedDict, closed=True):
    collection_endpoint: NotRequired["str"]
    """<p>FIPS-compliant collection endpoint used to submit index, search, and data upload requests to an OpenSearch Serverless collection. This endpoint uses FIPS 140-3 validated cryptography and is required for federal government workloads.</p>"""
    dashboard_endpoint: NotRequired["str"]
    """<p>FIPS-compliant endpoint used to access OpenSearch Dashboards. This endpoint uses FIPS 140-3 validated cryptography and is required for federal government workloads that need dashboard visualization capabilities.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> FipsEndpoints:
    out: FipsEndpoints = {}  # type: ignore[typeddict-item]
    if data.get("collectionEndpoint") is not None:
        out["collection_endpoint"] = data["collectionEndpoint"]
    if data.get("dashboardEndpoint") is not None:
        out["dashboard_endpoint"] = data["dashboardEndpoint"]
    return out
