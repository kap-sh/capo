"""Generated from Smithy shape ``com.amazonaws.macie2#DescribeBucketsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_bucket_metadata
    import capo_macie2.types.__string


class DescribeBucketsResponse(TypedDict, closed=True):
    buckets: NotRequired[
        "capo_macie2.types.__list_of_bucket_metadata.__listOfBucketMetadata"
    ]
    """<p>An array of objects, one for each bucket that matches the filter criteria specified in the request.</p>"""
    next_token: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeBucketsResponse:
    out: DescribeBucketsResponse = {}  # type: ignore[typeddict-item]
    if data.get("buckets") is not None:
        import capo_macie2.types.__list_of_bucket_metadata

        out["buckets"] = capo_macie2.types.__list_of_bucket_metadata._deserialize_json(
            data["buckets"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
