"""Generated from Smithy shape ``com.amazonaws.sagemaker#TextGenerationResolvedAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.base_model_name


class TextGenerationResolvedAttributes(TypedDict, closed=True):
    base_model_name: NotRequired["capo_sagemaker.types.base_model_name.BaseModelName"]
    """<p>The name of the base model to fine-tune.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TextGenerationResolvedAttributes:
    out: TextGenerationResolvedAttributes = {}  # type: ignore[typeddict-item]
    if data.get("BaseModelName") is not None:
        out["base_model_name"] = data["BaseModelName"]
    return out
