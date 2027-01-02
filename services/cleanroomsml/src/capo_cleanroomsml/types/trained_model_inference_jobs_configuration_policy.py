"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#TrainedModelInferenceJobsConfigurationPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanroomsml.types.logs_configuration_policy_list
    import capo_cleanroomsml.types.trained_model_inference_max_output_size


class TrainedModelInferenceJobsConfigurationPolicy(TypedDict, closed=True):
    container_logs: NotRequired[
        "capo_cleanroomsml.types.logs_configuration_policy_list.LogsConfigurationPolicyList"
    ]
    """<p>The logs container for the trained model inference job.</p>"""
    max_output_size: NotRequired[
        "capo_cleanroomsml.types.trained_model_inference_max_output_size.TrainedModelInferenceMaxOutputSize"
    ]
    """<p>The maximum allowed size of the output of the trained model inference job.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TrainedModelInferenceJobsConfigurationPolicy) -> dict:
    out: dict = {}
    if "container_logs" in value:
        import capo_cleanroomsml.types.logs_configuration_policy_list

        out["containerLogs"] = (
            capo_cleanroomsml.types.logs_configuration_policy_list._serialize_json(
                value["container_logs"]
            )
        )
    if "max_output_size" in value:
        import capo_cleanroomsml.types.trained_model_inference_max_output_size

        out["maxOutputSize"] = (
            capo_cleanroomsml.types.trained_model_inference_max_output_size._serialize_json(
                value["max_output_size"]
            )
        )
    return out


def _deserialize_json(data: dict) -> TrainedModelInferenceJobsConfigurationPolicy:
    out: TrainedModelInferenceJobsConfigurationPolicy = {}  # type: ignore[typeddict-item]
    if data.get("containerLogs") is not None:
        import capo_cleanroomsml.types.logs_configuration_policy_list

        out["container_logs"] = (
            capo_cleanroomsml.types.logs_configuration_policy_list._deserialize_json(
                data["containerLogs"]
            )
        )
    if data.get("maxOutputSize") is not None:
        import capo_cleanroomsml.types.trained_model_inference_max_output_size

        out["max_output_size"] = (
            capo_cleanroomsml.types.trained_model_inference_max_output_size._deserialize_json(
                data["maxOutputSize"]
            )
        )
    return out
