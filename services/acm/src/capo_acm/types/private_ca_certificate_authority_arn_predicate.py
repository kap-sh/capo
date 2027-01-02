"""Generated from Smithy shape ``com.amazonaws.acm#PrivateCaCertificateAuthorityArnPredicate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm.types.inventory_certificate_authority_arn
    import capo_acm.types.private_ca_certificate_authority_relationship


class PrivateCaCertificateAuthorityArnPredicate(TypedDict, closed=True):
    value: "capo_acm.types.inventory_certificate_authority_arn.InventoryCertificateAuthorityArn"
    """The ARN of the AWS Private CA certificate authority."""
    relationship: "capo_acm.types.private_ca_certificate_authority_relationship.PrivateCaCertificateAuthorityRelationship"
    """How a matching certificate relates to the certificate authority."""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PrivateCaCertificateAuthorityArnPredicate) -> dict:
    out: dict = {}
    out["Value"] = value["value"]
    import capo_acm.types.private_ca_certificate_authority_relationship

    out["Relationship"] = (
        capo_acm.types.private_ca_certificate_authority_relationship._serialize_aws_json_1_1(
            value["relationship"]
        )
    )
    return out
