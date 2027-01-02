"""Generated from Smithy shape ``com.amazonaws.ssm#PatchBaselineIdentityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.patch_baseline_identity

PatchBaselineIdentityList: TypeAlias = list[
    "capo_ssm.types.patch_baseline_identity.PatchBaselineIdentity"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PatchBaselineIdentityList:
    import capo_ssm.types.patch_baseline_identity

    out: PatchBaselineIdentityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.patch_baseline_identity._deserialize_aws_json_1_1(item)
        )
    return out
