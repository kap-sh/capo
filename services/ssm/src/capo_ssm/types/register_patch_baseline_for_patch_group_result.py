"""Generated from Smithy shape ``com.amazonaws.ssm#RegisterPatchBaselineForPatchGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.baseline_id
    import capo_ssm.types.patch_group


class RegisterPatchBaselineForPatchGroupResult(TypedDict, closed=True):
    baseline_id: NotRequired["capo_ssm.types.baseline_id.BaselineId"]
    """<p>The ID of the patch baseline the patch group was registered with.</p>"""
    patch_group: NotRequired["capo_ssm.types.patch_group.PatchGroup"]
    """<p>The name of the patch group registered with the patch baseline.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RegisterPatchBaselineForPatchGroupResult:
    out: RegisterPatchBaselineForPatchGroupResult = {}  # type: ignore[typeddict-item]
    if data.get("BaselineId") is not None:
        out["baseline_id"] = data["BaselineId"]
    if data.get("PatchGroup") is not None:
        out["patch_group"] = data["PatchGroup"]
    return out
