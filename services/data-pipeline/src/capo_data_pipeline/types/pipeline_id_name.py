"""Generated from Smithy shape ``com.amazonaws.datapipeline#PipelineIdName``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_data_pipeline.types.id


class PipelineIdName(TypedDict, closed=True):
    id: NotRequired["capo_data_pipeline.types.id.id"]
    """<p>The ID of the pipeline that was assigned by AWS Data Pipeline. This is a string of the form <code>df-297EG78HU43EEXAMPLE</code>.</p>"""
    name: NotRequired["capo_data_pipeline.types.id.id"]
    """<p>The name of the pipeline.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PipelineIdName:
    out: PipelineIdName = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
