"""Generated from Smithy shape ``com.amazonaws.sagemaker#AddTagsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.tag_list


class AddTagsOutput(TypedDict, closed=True):
    tags: NotRequired["capo_sagemaker.types.tag_list.TagList"]
    """<p>A list of tags associated with the SageMaker resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AddTagsOutput:
    out: AddTagsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_sagemaker.types.tag_list

        out["tags"] = capo_sagemaker.types.tag_list._deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out
