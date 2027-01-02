"""Generated from Smithy shape ``com.amazonaws.ssm#PatchGroupPatchBaselineMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.patch_baseline_identity
    import capo_ssm.types.patch_group


class PatchGroupPatchBaselineMapping(TypedDict, closed=True):
    patch_group: NotRequired["capo_ssm.types.patch_group.PatchGroup"]
    """<p>The name of the patch group registered with the patch baseline.</p>"""
    baseline_identity: NotRequired[
        "capo_ssm.types.patch_baseline_identity.PatchBaselineIdentity"
    ]
    """<p>The patch baseline the patch group is registered with.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PatchGroupPatchBaselineMapping:
    out: PatchGroupPatchBaselineMapping = {}  # type: ignore[typeddict-item]
    if data.get("PatchGroup") is not None:
        out["patch_group"] = data["PatchGroup"]
    if data.get("BaselineIdentity") is not None:
        import capo_ssm.types.patch_baseline_identity

        out["baseline_identity"] = (
            capo_ssm.types.patch_baseline_identity._deserialize_aws_json_1_1(
                data["BaselineIdentity"]
            )
        )
    return out
