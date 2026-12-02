"""Generated from Smithy shape ``com.amazonaws.acmpca#BatchCreateCertificateAuthorityReplicaRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm_pca.types.arn
    import capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry_list


class BatchCreateCertificateAuthorityReplicaRequest(TypedDict, closed=True):
    certificate_authority_arn: "capo_acm_pca.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the primary CA to replicate. This must be of the form:</p> <p> <code>arn:aws:acm-pca:<i>region</i>:<i>account</i>:certificate-authority/<i>a1b2c3d4-5678-90ab-cdef-EXAMPLE11111</i> </code> </p>"""
    replicas: "capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry_list.BatchCreateCertificateAuthorityReplicaRequestEntryList"
    """<p>The replicas to create, one entry for each replica Region. You can specify up to 20 entries.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(
    value: BatchCreateCertificateAuthorityReplicaRequest,
) -> dict:
    out: dict = {}
    out["CertificateAuthorityArn"] = value["certificate_authority_arn"]
    import capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry_list

    out["Replicas"] = (
        capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry_list.serialize_aws_json_1_1(
            value["replicas"]
        )
    )
    return out


def deserialize_aws_json_1_1(
    data: dict,
) -> BatchCreateCertificateAuthorityReplicaRequest:
    out: BatchCreateCertificateAuthorityReplicaRequest = {}  # type: ignore[typeddict-item]
    if data.get("CertificateAuthorityArn") is not None:
        out["certificate_authority_arn"] = data["CertificateAuthorityArn"]
    else:
        out["certificate_authority_arn"] = ""
    if data.get("Replicas") is not None:
        import capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry_list

        out["replicas"] = (
            capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry_list.deserialize_aws_json_1_1(
                data["Replicas"]
            )
        )
    else:
        out["replicas"] = []
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BatchCreateCertificateAuthorityReplicaRequest) -> dict:
    out: dict = {}
    out["CertificateAuthorityArn"] = value["certificate_authority_arn"]
    import capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry_list

    out["Replicas"] = (
        capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry_list.serialize_cbor(
            value["replicas"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> BatchCreateCertificateAuthorityReplicaRequest:
    out: BatchCreateCertificateAuthorityReplicaRequest = {}  # type: ignore[typeddict-item]
    if data.get("CertificateAuthorityArn") is not None:
        out["certificate_authority_arn"] = data["CertificateAuthorityArn"]
    else:
        out["certificate_authority_arn"] = ""
    if data.get("Replicas") is not None:
        import capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry_list

        out["replicas"] = (
            capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry_list.deserialize_cbor(
                data["Replicas"]
            )
        )
    else:
        out["replicas"] = []
    return out
