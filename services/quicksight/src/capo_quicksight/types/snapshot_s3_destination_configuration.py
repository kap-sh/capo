"""Generated from Smithy shape ``com.amazonaws.quicksight#SnapshotS3DestinationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.s3_bucket_configuration


class SnapshotS3DestinationConfiguration(TypedDict, closed=True):
    bucket_configuration: (
        "capo_quicksight.types.s3_bucket_configuration.S3BucketConfiguration"
    )
    """<p>A structure that contains details about the Amazon S3 bucket that the generated dashboard snapshot is saved in.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SnapshotS3DestinationConfiguration) -> dict:
    out: dict = {}
    import capo_quicksight.types.s3_bucket_configuration

    out["BucketConfiguration"] = (
        capo_quicksight.types.s3_bucket_configuration._serialize_json(
            value["bucket_configuration"]
        )
    )
    return out


def _deserialize_json(data: dict) -> SnapshotS3DestinationConfiguration:
    out: SnapshotS3DestinationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("BucketConfiguration") is not None:
        import capo_quicksight.types.s3_bucket_configuration

        out["bucket_configuration"] = (
            capo_quicksight.types.s3_bucket_configuration._deserialize_json(
                data["BucketConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "SnapshotS3DestinationConfiguration.bucket_configuration required"
        )
    return out
