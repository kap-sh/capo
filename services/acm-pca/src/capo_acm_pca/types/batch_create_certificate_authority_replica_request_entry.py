"""Generated from Smithy shape ``com.amazonaws.acmpca#BatchCreateCertificateAuthorityReplicaRequestEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm_pca.types.aws_region
    import capo_acm_pca.types.client_token
    import capo_acm_pca.types.tag_list


class BatchCreateCertificateAuthorityReplicaRequestEntry(TypedDict, closed=True):
    replica_region: "capo_acm_pca.types.aws_region.AwsRegion"
    """<p>The Amazon Web Services Region in which to create the replica. Specify a Region other than the Region of the primary CA. If the Region is an opt-in Region, you must enable it for your account first.</p>"""
    tags: NotRequired["capo_acm_pca.types.tag_list.TagList"]
    """<p>The key-value pairs to attach to the replica. You can attach up to 50 tags to a private CA. Amazon Web Services Private CA doesn't copy the tags of the primary CA to the replica.</p>"""
    idempotency_token: "capo_acm_pca.types.client_token.ClientToken"
    """<p>A unique, case-sensitive string that ensures the <code>BatchCreateCertificateAuthorityReplica</code> request for this Region completes no more than one time. If this token matches a previous request, Amazon Web Services Private CA returns the same replica instead of creating another one.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(
    value: BatchCreateCertificateAuthorityReplicaRequestEntry,
) -> dict:
    out: dict = {}
    out["ReplicaRegion"] = value["replica_region"]
    if "tags" in value:
        import capo_acm_pca.types.tag_list

        out["Tags"] = capo_acm_pca.types.tag_list.serialize_aws_json_1_1(value["tags"])
    out["IdempotencyToken"] = value["idempotency_token"]
    return out


def deserialize_aws_json_1_1(
    data: dict,
) -> BatchCreateCertificateAuthorityReplicaRequestEntry:
    out: BatchCreateCertificateAuthorityReplicaRequestEntry = {}  # type: ignore[typeddict-item]
    if data.get("ReplicaRegion") is not None:
        out["replica_region"] = data["ReplicaRegion"]
    else:
        out["replica_region"] = ""
    if data.get("Tags") is not None:
        import capo_acm_pca.types.tag_list

        out["tags"] = capo_acm_pca.types.tag_list.deserialize_aws_json_1_1(data["Tags"])
    if data.get("IdempotencyToken") is not None:
        out["idempotency_token"] = data["IdempotencyToken"]
    else:
        out["idempotency_token"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BatchCreateCertificateAuthorityReplicaRequestEntry) -> dict:
    out: dict = {}
    out["ReplicaRegion"] = value["replica_region"]
    if "tags" in value:
        import capo_acm_pca.types.tag_list

        out["Tags"] = capo_acm_pca.types.tag_list.serialize_cbor(value["tags"])
    out["IdempotencyToken"] = value["idempotency_token"]
    return out


def deserialize_cbor(data: dict) -> BatchCreateCertificateAuthorityReplicaRequestEntry:
    out: BatchCreateCertificateAuthorityReplicaRequestEntry = {}  # type: ignore[typeddict-item]
    if data.get("ReplicaRegion") is not None:
        out["replica_region"] = data["ReplicaRegion"]
    else:
        out["replica_region"] = ""
    if data.get("Tags") is not None:
        import capo_acm_pca.types.tag_list

        out["tags"] = capo_acm_pca.types.tag_list.deserialize_cbor(data["Tags"])
    if data.get("IdempotencyToken") is not None:
        out["idempotency_token"] = data["IdempotencyToken"]
    else:
        out["idempotency_token"] = ""
    return out
