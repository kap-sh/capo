"""Generated from Smithy shape ``com.amazonaws.sagemaker#SpaceStorageSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ebs_storage_settings


class SpaceStorageSettings(TypedDict, closed=True):
    ebs_storage_settings: NotRequired[
        "capo_sagemaker.types.ebs_storage_settings.EbsStorageSettings"
    ]
    """<p>A collection of EBS storage settings for a space.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SpaceStorageSettings) -> dict:
    out: dict = {}
    if "ebs_storage_settings" in value:
        import capo_sagemaker.types.ebs_storage_settings

        out["EbsStorageSettings"] = (
            capo_sagemaker.types.ebs_storage_settings._serialize_aws_json_1_1(
                value["ebs_storage_settings"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> SpaceStorageSettings:
    out: SpaceStorageSettings = {}  # type: ignore[typeddict-item]
    if data.get("EbsStorageSettings") is not None:
        import capo_sagemaker.types.ebs_storage_settings

        out["ebs_storage_settings"] = (
            capo_sagemaker.types.ebs_storage_settings._deserialize_aws_json_1_1(
                data["EbsStorageSettings"]
            )
        )
    return out
