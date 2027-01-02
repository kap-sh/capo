"""Generated from Smithy shape ``com.amazonaws.opensearch#DetachDataSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.arn
    import capo_opensearch.types.id


class DetachDataSourceRequest(TypedDict, closed=True):
    id: "capo_opensearch.types.id.Id"
    """<p>The unique identifier or name of the OpenSearch application to detach the data source from.</p>"""
    data_source_arn: "capo_opensearch.types.arn.ARN"


# --- restJson1 ser/de ---
def _serialize_json(value: DetachDataSourceRequest) -> dict:
    out: dict = {}
    out["dataSourceArn"] = value["data_source_arn"]
    return out
