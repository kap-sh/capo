"""Generated from Smithy shape ``com.amazonaws.sagemaker#MultiModelConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_cache_setting


class MultiModelConfig(TypedDict, closed=True):
    model_cache_setting: NotRequired[
        "capo_sagemaker.types.model_cache_setting.ModelCacheSetting"
    ]
    """<p>Whether to cache models for a multi-model endpoint. By default, multi-model endpoints cache models so that a model does not have to be loaded into memory each time it is invoked. Some use cases do not benefit from model caching. For example, if an endpoint hosts a large number of models that are each invoked infrequently, the endpoint might perform better if you disable model caching. To disable model caching, set the value of this parameter to <code>Disabled</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MultiModelConfig) -> dict:
    out: dict = {}
    if "model_cache_setting" in value:
        import capo_sagemaker.types.model_cache_setting

        out["ModelCacheSetting"] = (
            capo_sagemaker.types.model_cache_setting._serialize_aws_json_1_1(
                value["model_cache_setting"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> MultiModelConfig:
    out: MultiModelConfig = {}  # type: ignore[typeddict-item]
    if data.get("ModelCacheSetting") is not None:
        import capo_sagemaker.types.model_cache_setting

        out["model_cache_setting"] = (
            capo_sagemaker.types.model_cache_setting._deserialize_aws_json_1_1(
                data["ModelCacheSetting"]
            )
        )
    return out
