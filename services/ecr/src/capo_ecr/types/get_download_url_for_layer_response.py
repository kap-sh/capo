"""Generated from Smithy shape ``com.amazonaws.ecr#GetDownloadUrlForLayerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.layer_digest
    import capo_ecr.types.url


class GetDownloadUrlForLayerResponse(TypedDict, closed=True):
    download_url: NotRequired["capo_ecr.types.url.Url"]
    """<p>The pre-signed Amazon S3 download URL for the requested layer.</p>"""
    layer_digest: NotRequired["capo_ecr.types.layer_digest.LayerDigest"]
    """<p>The digest of the image layer to download.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDownloadUrlForLayerResponse:
    out: GetDownloadUrlForLayerResponse = {}  # type: ignore[typeddict-item]
    if data.get("downloadUrl") is not None:
        out["download_url"] = data["downloadUrl"]
    if data.get("layerDigest") is not None:
        out["layer_digest"] = data["layerDigest"]
    return out
