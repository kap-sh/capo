"""Generated from Smithy shape ``com.amazonaws.bedrockagent#IngestionJobFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.ingestion_job_filter_attribute
    import capo_bedrock_agent.types.ingestion_job_filter_operator
    import capo_bedrock_agent.types.ingestion_job_filter_values


class IngestionJobFilter(TypedDict, closed=True):
    attribute: "capo_bedrock_agent.types.ingestion_job_filter_attribute.IngestionJobFilterAttribute"
    """<p>The name of field or attribute to apply the filter.</p>"""
    operator: "capo_bedrock_agent.types.ingestion_job_filter_operator.IngestionJobFilterOperator"
    """<p>The operation to apply to the field or attribute.</p>"""
    values: (
        "capo_bedrock_agent.types.ingestion_job_filter_values.IngestionJobFilterValues"
    )
    """<p>A list of values that belong to the field or attribute.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IngestionJobFilter) -> dict:
    out: dict = {}
    import capo_bedrock_agent.types.ingestion_job_filter_attribute

    out["attribute"] = (
        capo_bedrock_agent.types.ingestion_job_filter_attribute._serialize_json(
            value["attribute"]
        )
    )
    import capo_bedrock_agent.types.ingestion_job_filter_operator

    out["operator"] = (
        capo_bedrock_agent.types.ingestion_job_filter_operator._serialize_json(
            value["operator"]
        )
    )
    import capo_bedrock_agent.types.ingestion_job_filter_values

    out["values"] = (
        capo_bedrock_agent.types.ingestion_job_filter_values._serialize_json(
            value["values"]
        )
    )
    return out
