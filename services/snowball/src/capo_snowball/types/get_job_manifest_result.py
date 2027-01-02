"""Generated from Smithy shape ``com.amazonaws.snowball#GetJobManifestResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_snowball.types.string


class GetJobManifestResult(TypedDict, closed=True):
    manifest_uri: NotRequired["capo_snowball.types.string.String"]
    """<p>The Amazon S3 presigned URL for the manifest file associated with the specified <code>JobId</code> value.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetJobManifestResult:
    out: GetJobManifestResult = {}  # type: ignore[typeddict-item]
    if data.get("ManifestURI") is not None:
        out["manifest_uri"] = data["ManifestURI"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetJobManifestResult:
    out: GetJobManifestResult = {}  # type: ignore[typeddict-item]
    if data.get("ManifestURI") is not None:
        out["manifest_uri"] = data["ManifestURI"]
    return out
