"""Generated from Smithy shape ``com.amazonaws.amplifybackend#ListS3BucketsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string
    import capo_amplifybackend.types.list_of_s3_bucket_info


class ListS3BucketsResponse(TypedDict, closed=True):
    buckets: NotRequired[
        "capo_amplifybackend.types.list_of_s3_bucket_info.ListOfS3BucketInfo"
    ]
    """<p>The list of S3 buckets.</p>"""
    next_token: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>Reserved for future use.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListS3BucketsResponse:
    out: ListS3BucketsResponse = {}  # type: ignore[typeddict-item]
    if data.get("buckets") is not None:
        import capo_amplifybackend.types.list_of_s3_bucket_info

        out["buckets"] = (
            capo_amplifybackend.types.list_of_s3_bucket_info._deserialize_json(
                data["buckets"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
