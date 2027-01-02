"""Generated from Smithy shape ``com.amazonaws.sagemaker#SpaceSharingSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.sharing_type


class SpaceSharingSettings(TypedDict, closed=True):
    sharing_type: NotRequired["capo_sagemaker.types.sharing_type.SharingType"]
    """<p>Specifies the sharing type of the space.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SpaceSharingSettings) -> dict:
    out: dict = {}
    if "sharing_type" in value:
        import capo_sagemaker.types.sharing_type

        out["SharingType"] = capo_sagemaker.types.sharing_type._serialize_aws_json_1_1(
            value["sharing_type"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> SpaceSharingSettings:
    out: SpaceSharingSettings = {}  # type: ignore[typeddict-item]
    if data.get("SharingType") is not None:
        import capo_sagemaker.types.sharing_type

        out["sharing_type"] = (
            capo_sagemaker.types.sharing_type._deserialize_aws_json_1_1(
                data["SharingType"]
            )
        )
    return out
