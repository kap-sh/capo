"""Generated from Smithy shape ``com.amazonaws.datapipeline#AddTagsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_data_pipeline.types.id
    import capo_data_pipeline.types.tag_list


class AddTagsInput(TypedDict, closed=True):
    pipeline_id: "capo_data_pipeline.types.id.id"
    """<p>The ID of the pipeline.</p>"""
    tags: "capo_data_pipeline.types.tag_list.tagList"
    """<p>The tags to add, as key/value pairs.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AddTagsInput) -> dict:
    out: dict = {}
    out["pipelineId"] = value["pipeline_id"]
    import capo_data_pipeline.types.tag_list

    out["tags"] = capo_data_pipeline.types.tag_list._serialize_aws_json_1_1(
        value["tags"]
    )
    return out
