"""Generated from Smithy shape ``com.amazonaws.sagemakertrainingsessionruntime#SampleOperationConfig``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_sagemakertrainingsessionruntime.errors import (
    SerializationError,
)
from capo_sagemakertrainingsessionruntime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_sagemakertrainingsessionruntime.types.compute_logprobs_config
    import capo_sagemakertrainingsessionruntime.types.load_weights_for_sampling_config
    import capo_sagemakertrainingsessionruntime.types.sample_config


class SampleOperationConfigSampleMember(TypedDict, closed=True):
    sample: "capo_sagemakertrainingsessionruntime.types.sample_config.SampleConfig"


class SampleOperationConfigComputeLogprobsMember(TypedDict, closed=True):
    computeLogprobs: "capo_sagemakertrainingsessionruntime.types.compute_logprobs_config.ComputeLogprobsConfig"


class SampleOperationConfigLoadWeightsForSamplingMember(TypedDict, closed=True):
    loadWeightsForSampling: "capo_sagemakertrainingsessionruntime.types.load_weights_for_sampling_config.LoadWeightsForSamplingConfig"


SampleOperationConfig: TypeAlias = (
    SampleOperationConfigSampleMember
    | SampleOperationConfigComputeLogprobsMember
    | SampleOperationConfigLoadWeightsForSamplingMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: SampleOperationConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SampleOperationConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "sample" in value:
        import capo_sagemakertrainingsessionruntime.types.sample_config

        return {
            "sample": capo_sagemakertrainingsessionruntime.types.sample_config._serialize_json(
                value["sample"]
            )
        }
    elif "computeLogprobs" in value:
        import capo_sagemakertrainingsessionruntime.types.compute_logprobs_config

        return {
            "computeLogprobs": capo_sagemakertrainingsessionruntime.types.compute_logprobs_config._serialize_json(
                value["computeLogprobs"]
            )
        }
    elif "loadWeightsForSampling" in value:
        import capo_sagemakertrainingsessionruntime.types.load_weights_for_sampling_config

        return {
            "loadWeightsForSampling": capo_sagemakertrainingsessionruntime.types.load_weights_for_sampling_config._serialize_json(
                value["loadWeightsForSampling"]
            )
        }
    else:
        raise SerializationError("SampleOperationConfig: no variant present")


def _redact_sensitive(value: SampleOperationConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sample" in value:
        import capo_sagemakertrainingsessionruntime.types.sample_config

        out["sample"] = (
            capo_sagemakertrainingsessionruntime.types.sample_config._redact_sensitive(
                value["sample"]
            )
        )
    if "computeLogprobs" in value:
        import capo_sagemakertrainingsessionruntime.types.compute_logprobs_config

        out["computeLogprobs"] = (
            capo_sagemakertrainingsessionruntime.types.compute_logprobs_config._redact_sensitive(
                value["computeLogprobs"]
            )
        )
    return out
