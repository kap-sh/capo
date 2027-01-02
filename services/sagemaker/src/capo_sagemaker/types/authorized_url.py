"""Generated from Smithy shape ``com.amazonaws.sagemaker#AuthorizedUrl``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.local_path
    import capo_sagemaker.types.long_s3_uri


class AuthorizedUrl(TypedDict, closed=True):
    url: NotRequired["capo_sagemaker.types.long_s3_uri.LongS3Uri"]
    """<p>The presigned S3 URL that provides temporary, secure access to download the file. URLs expire within 15 minutes for security purposes.</p>"""
    local_path: NotRequired["capo_sagemaker.types.local_path.LocalPath"]
    """<p>The recommended local file path where the downloaded file should be stored to maintain proper directory structure and file organization.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AuthorizedUrl:
    out: AuthorizedUrl = {}  # type: ignore[typeddict-item]
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    if data.get("LocalPath") is not None:
        out["local_path"] = data["LocalPath"]
    return out
