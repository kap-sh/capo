"""Generated from Smithy shape ``com.amazonaws.ssm#EffectivePatch``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.patch
    import capo_ssm.types.patch_status


class EffectivePatch(TypedDict, closed=True):
    patch: NotRequired["capo_ssm.types.patch.Patch"]
    """<p>Provides metadata for a patch, including information such as the KB ID, severity, classification and a URL for where more information can be obtained about the patch.</p>"""
    patch_status: NotRequired["capo_ssm.types.patch_status.PatchStatus"]
    """<p>The status of the patch in a patch baseline. This includes information about whether the patch is currently approved, due to be approved by a rule, explicitly approved, or explicitly rejected and the date the patch was or will be approved.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EffectivePatch:
    out: EffectivePatch = {}  # type: ignore[typeddict-item]
    if data.get("Patch") is not None:
        import capo_ssm.types.patch

        out["patch"] = capo_ssm.types.patch._deserialize_aws_json_1_1(data["Patch"])
    if data.get("PatchStatus") is not None:
        import capo_ssm.types.patch_status

        out["patch_status"] = capo_ssm.types.patch_status._deserialize_aws_json_1_1(
            data["PatchStatus"]
        )
    return out
