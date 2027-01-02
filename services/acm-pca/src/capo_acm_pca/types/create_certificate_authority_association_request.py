"""Generated from Smithy shape ``com.amazonaws.acmpca#CreateCertificateAuthorityAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm_pca.types.arn
    import capo_acm_pca.types.associated_resource_arn


class CreateCertificateAuthorityAssociationRequest(TypedDict, closed=True):
    certificate_authority_arn: "capo_acm_pca.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the service-affiliated private CA to associate the resource with.</p>"""
    associated_resource_arn: (
        "capo_acm_pca.types.associated_resource_arn.AssociatedResourceArn"
    )
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services resource to associate with the private CA.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: CreateCertificateAuthorityAssociationRequest,
) -> dict:
    out: dict = {}
    out["CertificateAuthorityArn"] = value["certificate_authority_arn"]
    out["AssociatedResourceArn"] = value["associated_resource_arn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateCertificateAuthorityAssociationRequest) -> dict:
    out: dict = {}
    out["CertificateAuthorityArn"] = value["certificate_authority_arn"]
    out["AssociatedResourceArn"] = value["associated_resource_arn"]
    return out
