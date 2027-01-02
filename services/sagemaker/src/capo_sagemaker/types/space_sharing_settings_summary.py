"""Generated from Smithy shape ``com.amazonaws.sagemaker#SpaceSharingSettingsSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.sharing_type


class SpaceSharingSettingsSummary(TypedDict, closed=True):
    sharing_type: NotRequired["capo_sagemaker.types.sharing_type.SharingType"]
    """<p>Specifies the sharing type of the space.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SpaceSharingSettingsSummary:
    out: SpaceSharingSettingsSummary = {}  # type: ignore[typeddict-item]
    if data.get("SharingType") is not None:
        import capo_sagemaker.types.sharing_type

        out["sharing_type"] = (
            capo_sagemaker.types.sharing_type._deserialize_aws_json_1_1(
                data["SharingType"]
            )
        )
    return out
