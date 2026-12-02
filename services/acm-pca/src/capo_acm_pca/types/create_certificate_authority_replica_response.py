"""Generated from Smithy shape ``com.amazonaws.acmpca#CreateCertificateAuthorityReplicaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm_pca.types.replica


class CreateCertificateAuthorityReplicaResponse(TypedDict, closed=True):
    replica: NotRequired["capo_acm_pca.types.replica.Replica"]
    """<p>The replica that Amazon Web Services Private CA started to create. A new replica has the status <code>CREATING</code>. If you retry the request with the same idempotency token, Amazon Web Services Private CA returns the replica from the original request.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateCertificateAuthorityReplicaResponse) -> dict:
    out: dict = {}
    if "replica" in value:
        import capo_acm_pca.types.replica

        out["Replica"] = capo_acm_pca.types.replica.serialize_aws_json_1_1(
            value["replica"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateCertificateAuthorityReplicaResponse:
    out: CreateCertificateAuthorityReplicaResponse = {}  # type: ignore[typeddict-item]
    if data.get("Replica") is not None:
        import capo_acm_pca.types.replica

        out["replica"] = capo_acm_pca.types.replica.deserialize_aws_json_1_1(
            data["Replica"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateCertificateAuthorityReplicaResponse) -> dict:
    out: dict = {}
    if "replica" in value:
        import capo_acm_pca.types.replica

        out["Replica"] = capo_acm_pca.types.replica.serialize_cbor(value["replica"])
    return out


def deserialize_cbor(data: dict) -> CreateCertificateAuthorityReplicaResponse:
    out: CreateCertificateAuthorityReplicaResponse = {}  # type: ignore[typeddict-item]
    if data.get("Replica") is not None:
        import capo_acm_pca.types.replica

        out["replica"] = capo_acm_pca.types.replica.deserialize_cbor(data["Replica"])
    return out
