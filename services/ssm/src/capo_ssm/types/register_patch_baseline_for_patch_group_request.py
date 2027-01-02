"""Generated from Smithy shape ``com.amazonaws.ssm#RegisterPatchBaselineForPatchGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.baseline_id
    import capo_ssm.types.patch_group


class RegisterPatchBaselineForPatchGroupRequest(TypedDict, closed=True):
    baseline_id: "capo_ssm.types.baseline_id.BaselineId"
    """<p>The ID of the patch baseline to register with the patch group.</p>"""
    patch_group: "capo_ssm.types.patch_group.PatchGroup"
    """<p>The name of the patch group to be registered with the patch baseline.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RegisterPatchBaselineForPatchGroupRequest) -> dict:
    out: dict = {}
    out["BaselineId"] = value["baseline_id"]
    out["PatchGroup"] = value["patch_group"]
    return out
