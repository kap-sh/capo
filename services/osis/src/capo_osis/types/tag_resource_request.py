"""Generated from Smithy shape ``com.amazonaws.osis#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_osis.types.pipeline_arn
    import capo_osis.types.tag_list


class TagResourceRequest(TypedDict, closed=True):
    arn: "capo_osis.types.pipeline_arn.PipelineArn"
    """<p>The Amazon Resource Name (ARN) of the pipeline to tag.</p>"""
    tags: "capo_osis.types.tag_list.TagList"
    """<p>The list of key-value tags to add to the pipeline.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_osis.types.tag_list

    out["Tags"] = capo_osis.types.tag_list._serialize_json(value["tags"])
    return out
