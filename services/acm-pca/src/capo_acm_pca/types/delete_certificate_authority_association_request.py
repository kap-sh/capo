"""Generated from Smithy shape ``com.amazonaws.acmpca#DeleteCertificateAuthorityAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm_pca.types.arn
    import capo_acm_pca.types.associated_resource_arn


class DeleteCertificateAuthorityAssociationRequest(TypedDict, closed=True):
    certificate_authority_arn: "capo_acm_pca.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the service-affiliated private CA whose association you want to remove.</p>"""
    associated_resource_arn: (
        "capo_acm_pca.types.associated_resource_arn.AssociatedResourceArn"
    )
    """<p>The Amazon Resource Name (ARN) of the associated Amazon Web Services resource to remove.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteCertificateAuthorityAssociationRequest) -> dict:
    out: dict = {}
    out["CertificateAuthorityArn"] = value["certificate_authority_arn"]
    out["AssociatedResourceArn"] = value["associated_resource_arn"]
    return out


def deserialize_aws_json_1_1(
    data: dict,
) -> DeleteCertificateAuthorityAssociationRequest:
    out: DeleteCertificateAuthorityAssociationRequest = {}  # type: ignore[typeddict-item]
    if data.get("CertificateAuthorityArn") is not None:
        out["certificate_authority_arn"] = data["CertificateAuthorityArn"]
    else:
        out["certificate_authority_arn"] = ""
    if data.get("AssociatedResourceArn") is not None:
        out["associated_resource_arn"] = data["AssociatedResourceArn"]
    else:
        out["associated_resource_arn"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteCertificateAuthorityAssociationRequest) -> dict:
    out: dict = {}
    out["CertificateAuthorityArn"] = value["certificate_authority_arn"]
    out["AssociatedResourceArn"] = value["associated_resource_arn"]
    return out


def deserialize_cbor(data: dict) -> DeleteCertificateAuthorityAssociationRequest:
    out: DeleteCertificateAuthorityAssociationRequest = {}  # type: ignore[typeddict-item]
    if data.get("CertificateAuthorityArn") is not None:
        out["certificate_authority_arn"] = data["CertificateAuthorityArn"]
    else:
        out["certificate_authority_arn"] = ""
    if data.get("AssociatedResourceArn") is not None:
        out["associated_resource_arn"] = data["AssociatedResourceArn"]
    else:
        out["associated_resource_arn"] = ""
    return out
