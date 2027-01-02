"""Generated from Smithy shape ``com.amazonaws.codebuild#SandboxSessionPhases``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codebuild.types.sandbox_session_phase

SandboxSessionPhases: TypeAlias = list[
    "capo_codebuild.types.sandbox_session_phase.SandboxSessionPhase"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SandboxSessionPhases:
    import capo_codebuild.types.sandbox_session_phase

    out: SandboxSessionPhases = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codebuild.types.sandbox_session_phase._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SandboxSessionPhases:
    import capo_codebuild.types.sandbox_session_phase

    out: SandboxSessionPhases = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codebuild.types.sandbox_session_phase._deserialize_cbor(item))
    return out
