"""Generated from Smithy shape ``com.amazonaws.fsx#DescribeFileCachesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.file_caches
    import capo_fsx.types.next_token


class DescribeFileCachesResponse(TypedDict, closed=True):
    file_caches: NotRequired["capo_fsx.types.file_caches.FileCaches"]
    """<p>The response object for the <code>DescribeFileCaches</code> operation.</p>"""
    next_token: NotRequired["capo_fsx.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeFileCachesResponse:
    out: DescribeFileCachesResponse = {}  # type: ignore[typeddict-item]
    if data.get("FileCaches") is not None:
        import capo_fsx.types.file_caches

        out["file_caches"] = capo_fsx.types.file_caches._deserialize_aws_json_1_1(
            data["FileCaches"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
