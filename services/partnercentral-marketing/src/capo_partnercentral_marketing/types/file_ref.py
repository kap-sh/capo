"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#FileRef``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.s3_uri
    import capo_partnercentral_marketing.types.s3_version_id


class FileRef(TypedDict, closed=True):
    s3_uri: "capo_partnercentral_marketing.types.s3_uri.S3Uri"
    """The `s3://` location of the file."""
    version_id: "capo_partnercentral_marketing.types.s3_version_id.S3VersionId"
    """The version of the object to take: the `VersionId` the staging upload returned."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FileRef) -> dict:
    out: dict = {}
    out["S3Uri"] = value["s3_uri"]
    out["VersionId"] = value["version_id"]
    return out
