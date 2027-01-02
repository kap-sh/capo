"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#CreateTrustStoreInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.s3_bucket
    import capo_elastic_load_balancing_v2.types.s3_key
    import capo_elastic_load_balancing_v2.types.s3_object_version
    import capo_elastic_load_balancing_v2.types.tag_list
    import capo_elastic_load_balancing_v2.types.trust_store_name


class CreateTrustStoreInput(TypedDict, closed=True):
    name: NotRequired[
        "capo_elastic_load_balancing_v2.types.trust_store_name.TrustStoreName"
    ]
    """<p>The name of the trust store.</p> <p>This name must be unique per region and can't be changed after creation.</p>"""
    ca_certificates_bundle_s3_bucket: NotRequired[
        "capo_elastic_load_balancing_v2.types.s3_bucket.S3Bucket"
    ]
    """<p>The Amazon S3 bucket for the ca certificates bundle.</p>"""
    ca_certificates_bundle_s3_key: NotRequired[
        "capo_elastic_load_balancing_v2.types.s3_key.S3Key"
    ]
    """<p>The Amazon S3 path for the ca certificates bundle.</p>"""
    ca_certificates_bundle_s3_object_version: NotRequired[
        "capo_elastic_load_balancing_v2.types.s3_object_version.S3ObjectVersion"
    ]
    """<p>The Amazon S3 object version for the ca certificates bundle. If undefined the current version is used.</p>"""
    tags: NotRequired["capo_elastic_load_balancing_v2.types.tag_list.TagList"]
    """<p>The tags to assign to the trust store.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateTrustStoreInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "name" in value:
        pairs.append((f"{key_prefix}Name", str(value["name"])))
    if "ca_certificates_bundle_s3_bucket" in value:
        pairs.append(
            (
                f"{key_prefix}CaCertificatesBundleS3Bucket",
                str(value["ca_certificates_bundle_s3_bucket"]),
            )
        )
    if "ca_certificates_bundle_s3_key" in value:
        pairs.append(
            (
                f"{key_prefix}CaCertificatesBundleS3Key",
                str(value["ca_certificates_bundle_s3_key"]),
            )
        )
    if "ca_certificates_bundle_s3_object_version" in value:
        pairs.append(
            (
                f"{key_prefix}CaCertificatesBundleS3ObjectVersion",
                str(value["ca_certificates_bundle_s3_object_version"]),
            )
        )
    if "tags" in value:
        import capo_elastic_load_balancing_v2.types.tag_list

        capo_elastic_load_balancing_v2.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
