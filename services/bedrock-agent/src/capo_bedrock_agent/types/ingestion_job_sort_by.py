"""Generated from Smithy shape ``com.amazonaws.bedrockagent#IngestionJobSortBy``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.ingestion_job_sort_by_attribute
    import capo_bedrock_agent.types.sort_order


class IngestionJobSortBy(TypedDict, closed=True):
    attribute: "capo_bedrock_agent.types.ingestion_job_sort_by_attribute.IngestionJobSortByAttribute"
    """<p>The name of field or attribute to apply sorting of data.</p>"""
    order: "capo_bedrock_agent.types.sort_order.SortOrder"
    """<p>The order for sorting the data.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IngestionJobSortBy) -> dict:
    out: dict = {}
    import capo_bedrock_agent.types.ingestion_job_sort_by_attribute

    out["attribute"] = (
        capo_bedrock_agent.types.ingestion_job_sort_by_attribute._serialize_json(
            value["attribute"]
        )
    )
    import capo_bedrock_agent.types.sort_order

    out["order"] = capo_bedrock_agent.types.sort_order._serialize_json(value["order"])
    return out
