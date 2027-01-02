"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#RevocationContent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.revocation_type
    import capo_elastic_load_balancing_v2.types.s3_bucket
    import capo_elastic_load_balancing_v2.types.s3_key
    import capo_elastic_load_balancing_v2.types.s3_object_version


class RevocationContent(TypedDict, closed=True):
    s3_bucket: NotRequired["capo_elastic_load_balancing_v2.types.s3_bucket.S3Bucket"]
    """<p>The Amazon S3 bucket for the revocation file.</p>"""
    s3_key: NotRequired["capo_elastic_load_balancing_v2.types.s3_key.S3Key"]
    """<p>The Amazon S3 path for the revocation file.</p>"""
    s3_object_version: NotRequired[
        "capo_elastic_load_balancing_v2.types.s3_object_version.S3ObjectVersion"
    ]
    """<p>The Amazon S3 object version of the revocation file.</p>"""
    revocation_type: NotRequired[
        "capo_elastic_load_balancing_v2.types.revocation_type.RevocationType"
    ]
    """<p>The type of revocation file.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RevocationContent, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "s3_bucket" in value:
        pairs.append((f"{key_prefix}S3Bucket", str(value["s3_bucket"])))
    if "s3_key" in value:
        pairs.append((f"{key_prefix}S3Key", str(value["s3_key"])))
    if "s3_object_version" in value:
        pairs.append((f"{key_prefix}S3ObjectVersion", str(value["s3_object_version"])))
    if "revocation_type" in value:
        import capo_elastic_load_balancing_v2.types.revocation_type

        capo_elastic_load_balancing_v2.types.revocation_type._serialize_query(
            value["revocation_type"], pairs, f"{key_prefix}RevocationType"
        )
