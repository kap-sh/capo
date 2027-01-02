"""Generated from Smithy shape ``com.amazonaws.macie2#S3ClassificationScopeExclusion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_s3_bucket_name


class S3ClassificationScopeExclusion(TypedDict, closed=True):
    bucket_names: NotRequired[
        "capo_macie2.types.__list_of_s3_bucket_name.__listOfS3BucketName"
    ]
    """<p>An array of strings, one for each S3 bucket that is excluded. Each string is the full name of an excluded bucket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> S3ClassificationScopeExclusion:
    out: S3ClassificationScopeExclusion = {}  # type: ignore[typeddict-item]
    if data.get("bucketNames") is not None:
        import capo_macie2.types.__list_of_s3_bucket_name

        out["bucket_names"] = (
            capo_macie2.types.__list_of_s3_bucket_name._deserialize_json(
                data["bucketNames"]
            )
        )
    return out
