"""Generated from Smithy shape ``com.amazonaws.ssm#PatchOrchestratorFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.patch_orchestrator_filter

PatchOrchestratorFilterList: TypeAlias = list[
    "capo_ssm.types.patch_orchestrator_filter.PatchOrchestratorFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PatchOrchestratorFilterList) -> list:
    import capo_ssm.types.patch_orchestrator_filter

    out: list = []
    for item in value:
        out.append(
            capo_ssm.types.patch_orchestrator_filter._serialize_aws_json_1_1(item)
        )
    return out
