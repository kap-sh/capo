"""Generated from Smithy shape ``com.amazonaws.codebuild#PhaseContexts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codebuild.types.phase_context

PhaseContexts: TypeAlias = list["capo_codebuild.types.phase_context.PhaseContext"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PhaseContexts:
    import capo_codebuild.types.phase_context

    out: PhaseContexts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codebuild.types.phase_context._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> PhaseContexts:
    import capo_codebuild.types.phase_context

    out: PhaseContexts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codebuild.types.phase_context._deserialize_cbor(item))
    return out
