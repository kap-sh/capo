"""Generated from Smithy shape ``com.amazonaws.acmpca#BatchCreateCertificateAuthorityReplicaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm_pca.types.failed_replicas
    import capo_acm_pca.types.replicas


class BatchCreateCertificateAuthorityReplicaResponse(TypedDict, closed=True):
    successful: NotRequired["capo_acm_pca.types.replicas.Replicas"]
    """<p>The replicas that Amazon Web Services Private CA started to create. A new replica has the status <code>CREATING</code>. If you retry an entry with the same idempotency token, Amazon Web Services Private CA returns the replica from the original request.</p>"""
    failed: NotRequired["capo_acm_pca.types.failed_replicas.FailedReplicas"]
    """<p>The replica Regions where the request failed, with the reason for each failure.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(
    value: BatchCreateCertificateAuthorityReplicaResponse,
) -> dict:
    out: dict = {}
    if "successful" in value:
        import capo_acm_pca.types.replicas

        out["Successful"] = capo_acm_pca.types.replicas.serialize_aws_json_1_1(
            value["successful"]
        )
    if "failed" in value:
        import capo_acm_pca.types.failed_replicas

        out["Failed"] = capo_acm_pca.types.failed_replicas.serialize_aws_json_1_1(
            value["failed"]
        )
    return out


def deserialize_aws_json_1_1(
    data: dict,
) -> BatchCreateCertificateAuthorityReplicaResponse:
    out: BatchCreateCertificateAuthorityReplicaResponse = {}  # type: ignore[typeddict-item]
    if data.get("Successful") is not None:
        import capo_acm_pca.types.replicas

        out["successful"] = capo_acm_pca.types.replicas.deserialize_aws_json_1_1(
            data["Successful"]
        )
    if data.get("Failed") is not None:
        import capo_acm_pca.types.failed_replicas

        out["failed"] = capo_acm_pca.types.failed_replicas.deserialize_aws_json_1_1(
            data["Failed"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BatchCreateCertificateAuthorityReplicaResponse) -> dict:
    out: dict = {}
    if "successful" in value:
        import capo_acm_pca.types.replicas

        out["Successful"] = capo_acm_pca.types.replicas.serialize_cbor(
            value["successful"]
        )
    if "failed" in value:
        import capo_acm_pca.types.failed_replicas

        out["Failed"] = capo_acm_pca.types.failed_replicas.serialize_cbor(
            value["failed"]
        )
    return out


def deserialize_cbor(data: dict) -> BatchCreateCertificateAuthorityReplicaResponse:
    out: BatchCreateCertificateAuthorityReplicaResponse = {}  # type: ignore[typeddict-item]
    if data.get("Successful") is not None:
        import capo_acm_pca.types.replicas

        out["successful"] = capo_acm_pca.types.replicas.deserialize_cbor(
            data["Successful"]
        )
    if data.get("Failed") is not None:
        import capo_acm_pca.types.failed_replicas

        out["failed"] = capo_acm_pca.types.failed_replicas.deserialize_cbor(
            data["Failed"]
        )
    return out
