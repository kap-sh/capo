"""Generated from Smithy shape ``com.amazonaws.sagemaker#EbsStorageSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.space_ebs_volume_size_in_gb


class EbsStorageSettings(TypedDict, closed=True):
    ebs_volume_size_in_gb: NotRequired[
        "capo_sagemaker.types.space_ebs_volume_size_in_gb.SpaceEbsVolumeSizeInGb"
    ]
    """<p>The size of an EBS storage volume for a space.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EbsStorageSettings) -> dict:
    out: dict = {}
    if "ebs_volume_size_in_gb" in value:
        out["EbsVolumeSizeInGb"] = value["ebs_volume_size_in_gb"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> EbsStorageSettings:
    out: EbsStorageSettings = {}  # type: ignore[typeddict-item]
    if data.get("EbsVolumeSizeInGb") is not None:
        out["ebs_volume_size_in_gb"] = data["EbsVolumeSizeInGb"]
    return out
