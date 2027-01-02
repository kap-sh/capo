"""Generated from Smithy shape ``com.amazonaws.codebuild#BuildBatchPhases``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codebuild.types.build_batch_phase

BuildBatchPhases: TypeAlias = list[
    "capo_codebuild.types.build_batch_phase.BuildBatchPhase"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BuildBatchPhases:
    import capo_codebuild.types.build_batch_phase

    out: BuildBatchPhases = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codebuild.types.build_batch_phase._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BuildBatchPhases:
    import capo_codebuild.types.build_batch_phase

    out: BuildBatchPhases = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codebuild.types.build_batch_phase._deserialize_cbor(item))
    return out
