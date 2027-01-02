"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceComponentDataCacheConfigSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.enable_caching


class InferenceComponentDataCacheConfigSummary(TypedDict, closed=True):
    enable_caching: NotRequired["capo_sagemaker.types.enable_caching.EnableCaching"]
    """<p>Indicates whether the inference component caches model artifacts as part of the auto scaling process.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InferenceComponentDataCacheConfigSummary:
    out: InferenceComponentDataCacheConfigSummary = {}  # type: ignore[typeddict-item]
    if data.get("EnableCaching") is not None:
        out["enable_caching"] = data["EnableCaching"]
    return out
