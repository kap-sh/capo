"""Generated from Smithy shape ``com.amazonaws.ssm#PatchGroupPatchBaselineMappingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.patch_group_patch_baseline_mapping

PatchGroupPatchBaselineMappingList: TypeAlias = list[
    "capo_ssm.types.patch_group_patch_baseline_mapping.PatchGroupPatchBaselineMapping"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PatchGroupPatchBaselineMappingList:
    import capo_ssm.types.patch_group_patch_baseline_mapping

    out: PatchGroupPatchBaselineMappingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.patch_group_patch_baseline_mapping._deserialize_aws_json_1_1(
                item
            )
        )
    return out
