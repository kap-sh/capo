"""Generated from Smithy shape ``com.amazonaws.ec2#DiskImageDetail``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.disk_image_format
    import capo_ec2.types.import_manifest_url
    import capo_ec2.types.long


class DiskImageDetail(TypedDict, closed=True):
    format: NotRequired["capo_ec2.types.disk_image_format.DiskImageFormat"]
    """<p>The disk image format.</p>"""
    bytes: NotRequired["capo_ec2.types.long.Long"]
    """<p>The size of the disk image, in GiB.</p>"""
    import_manifest_url: NotRequired[
        "capo_ec2.types.import_manifest_url.ImportManifestUrl"
    ]
    """<p>A presigned URL for the import manifest stored in Amazon S3 and presented here as an Amazon S3 presigned URL. For information about creating a presigned URL for an Amazon S3 object, read the "Query String Request Authentication Alternative" section of the <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/RESTAuthentication.html">Authenticating REST Requests</a> topic in the <i>Amazon Simple Storage Service Developer Guide</i>.</p> <p>For information about the import manifest referenced by this API action, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/manifest.html">VM Import Manifest</a>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DiskImageDetail, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "format" in value:
        import capo_ec2.types.disk_image_format

        capo_ec2.types.disk_image_format._serialize_ec2_query(
            value["format"], pairs, f"{key_prefix}Format"
        )
    if "bytes" in value:
        pairs.append((f"{key_prefix}Bytes", str(value["bytes"])))
    if "import_manifest_url" in value:
        pairs.append(
            (f"{key_prefix}ImportManifestUrl", str(value["import_manifest_url"]))
        )


def _redact_sensitive(value: DiskImageDetail) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "import_manifest_url" in value:
        out["import_manifest_url"] = "*** Sensitive Data Redacted ***"
    return out
