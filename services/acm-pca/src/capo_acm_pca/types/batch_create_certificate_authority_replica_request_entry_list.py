"""Generated from Smithy shape ``com.amazonaws.acmpca#BatchCreateCertificateAuthorityReplicaRequestEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry

BatchCreateCertificateAuthorityReplicaRequestEntryList: TypeAlias = list[
    "capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry.BatchCreateCertificateAuthorityReplicaRequestEntry"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(
    value: BatchCreateCertificateAuthorityReplicaRequestEntryList,
) -> list:
    import capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry

    out: list = []
    for item in value:
        out.append(
            capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(
    data: list,
) -> BatchCreateCertificateAuthorityReplicaRequestEntryList:
    import capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry

    out: BatchCreateCertificateAuthorityReplicaRequestEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry.deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(
    value: BatchCreateCertificateAuthorityReplicaRequestEntryList,
) -> list:
    import capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry

    out: list = []
    for item in value:
        out.append(
            capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry.serialize_cbor(
                item
            )
        )
    return out


def deserialize_cbor(
    data: list,
) -> BatchCreateCertificateAuthorityReplicaRequestEntryList:
    import capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry

    out: BatchCreateCertificateAuthorityReplicaRequestEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_acm_pca.types.batch_create_certificate_authority_replica_request_entry.deserialize_cbor(
                item
            )
        )
    return out
