"""Generated from Smithy shape ``com.amazonaws.acmpca#Association``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm_pca.types.arn
    import capo_acm_pca.types.associated_resource_arn
    import capo_acm_pca.types.t_stamp


class Association(TypedDict, closed=True):
    certificate_authority_arn: NotRequired["capo_acm_pca.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the service-affiliated private CA.</p>"""
    associated_resource_arn: NotRequired[
        "capo_acm_pca.types.associated_resource_arn.AssociatedResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services resource associated with the private CA.</p>"""
    created_at: NotRequired["capo_acm_pca.types.t_stamp.TStamp"]
    """<p>The date and time at which the association was created.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: Association) -> dict:
    out: dict = {}
    if "certificate_authority_arn" in value:
        out["CertificateAuthorityArn"] = value["certificate_authority_arn"]
    if "associated_resource_arn" in value:
        out["AssociatedResourceArn"] = value["associated_resource_arn"]
    if "created_at" in value:
        import capo_acm_pca.types.t_stamp

        out["CreatedAt"] = capo_acm_pca.types.t_stamp.serialize_aws_json_1_1(
            value["created_at"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> Association:
    out: Association = {}  # type: ignore[typeddict-item]
    if data.get("CertificateAuthorityArn") is not None:
        out["certificate_authority_arn"] = data["CertificateAuthorityArn"]
    if data.get("AssociatedResourceArn") is not None:
        out["associated_resource_arn"] = data["AssociatedResourceArn"]
    if data.get("CreatedAt") is not None:
        import capo_acm_pca.types.t_stamp

        out["created_at"] = capo_acm_pca.types.t_stamp.deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: Association) -> dict:
    out: dict = {}
    if "certificate_authority_arn" in value:
        out["CertificateAuthorityArn"] = value["certificate_authority_arn"]
    if "associated_resource_arn" in value:
        out["AssociatedResourceArn"] = value["associated_resource_arn"]
    if "created_at" in value:
        import capo_acm_pca.types.t_stamp

        out["CreatedAt"] = capo_acm_pca.types.t_stamp.serialize_cbor(
            value["created_at"]
        )
    return out


def deserialize_cbor(data: dict) -> Association:
    out: Association = {}  # type: ignore[typeddict-item]
    if data.get("CertificateAuthorityArn") is not None:
        out["certificate_authority_arn"] = data["CertificateAuthorityArn"]
    if data.get("AssociatedResourceArn") is not None:
        out["associated_resource_arn"] = data["AssociatedResourceArn"]
    if data.get("CreatedAt") is not None:
        import capo_acm_pca.types.t_stamp

        out["created_at"] = capo_acm_pca.types.t_stamp.deserialize_cbor(
            data["CreatedAt"]
        )
    return out
