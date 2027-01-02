"""Generated from Smithy shape ``com.amazonaws.greengrass#S3MachineLearningModelResourceData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string
    import capo_greengrass.types.resource_download_owner_setting


class S3MachineLearningModelResourceData(TypedDict, closed=True):
    destination_path: NotRequired["capo_greengrass.types.__string.__string"]
    """The absolute local path of the resource inside the Lambda environment."""
    owner_setting: NotRequired[
        "capo_greengrass.types.resource_download_owner_setting.ResourceDownloadOwnerSetting"
    ]
    s3_uri: NotRequired["capo_greengrass.types.__string.__string"]
    """The URI of the source model in an S3 bucket. The model package must be in tar.gz or .zip format."""


# --- restJson1 ser/de ---
def _serialize_json(value: S3MachineLearningModelResourceData) -> dict:
    out: dict = {}
    if "destination_path" in value:
        out["DestinationPath"] = value["destination_path"]
    if "owner_setting" in value:
        import capo_greengrass.types.resource_download_owner_setting

        out["OwnerSetting"] = (
            capo_greengrass.types.resource_download_owner_setting._serialize_json(
                value["owner_setting"]
            )
        )
    if "s3_uri" in value:
        out["S3Uri"] = value["s3_uri"]
    return out


def _deserialize_json(data: dict) -> S3MachineLearningModelResourceData:
    out: S3MachineLearningModelResourceData = {}  # type: ignore[typeddict-item]
    if data.get("DestinationPath") is not None:
        out["destination_path"] = data["DestinationPath"]
    if data.get("OwnerSetting") is not None:
        import capo_greengrass.types.resource_download_owner_setting

        out["owner_setting"] = (
            capo_greengrass.types.resource_download_owner_setting._deserialize_json(
                data["OwnerSetting"]
            )
        )
    if data.get("S3Uri") is not None:
        out["s3_uri"] = data["S3Uri"]
    return out
