"""Generated from Smithy shape ``com.amazonaws.assurance#S3ConnectionDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.expected_bucket_owner
    import capo_assurance.types.source_uri


class S3ConnectionDetails(TypedDict, closed=True):
    source_uri: "capo_assurance.types.source_uri.SourceUri"
    """<p>The Amazon S3 URI of the connection. To delete the connection, pass this value to <code>DeleteEnvironmentConnection</code> in <code>providerConfig.s3.sourceUri</code>.</p>"""
    expected_bucket_owner: NotRequired[
        "capo_assurance.types.expected_bucket_owner.ExpectedBucketOwner"
    ]
    """<p>The ID of the AWS account that must own the bucket. Absent if the connection doesn't specify an expected bucket owner.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: S3ConnectionDetails) -> dict:
    out: dict = {}
    out["sourceUri"] = value["source_uri"]
    if "expected_bucket_owner" in value:
        out["expectedBucketOwner"] = value["expected_bucket_owner"]
    return out


def deserialize_cbor(data: dict) -> S3ConnectionDetails:
    out: S3ConnectionDetails = {}  # type: ignore[typeddict-item]
    if data.get("sourceUri") is not None:
        out["source_uri"] = data["sourceUri"]
    else:
        out["source_uri"] = ""
    if data.get("expectedBucketOwner") is not None:
        out["expected_bucket_owner"] = data["expectedBucketOwner"]
    return out
