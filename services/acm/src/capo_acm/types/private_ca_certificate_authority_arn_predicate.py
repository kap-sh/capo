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
def serialize_aws_json_1_1(value: PrivateCaCertificateAuthorityArnPredicate) -> dict:
    out: dict = {}
    out["Value"] = value["value"]
    import capo_acm.types.private_ca_certificate_authority_relationship

    out["Relationship"] = (
        capo_acm.types.private_ca_certificate_authority_relationship.serialize_aws_json_1_1(
            value["relationship"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> PrivateCaCertificateAuthorityArnPredicate:
    out: PrivateCaCertificateAuthorityArnPredicate = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    else:
        out["value"] = ""
    if data.get("Relationship") is not None:
        import capo_acm.types.private_ca_certificate_authority_relationship

        out["relationship"] = (
            capo_acm.types.private_ca_certificate_authority_relationship.deserialize_aws_json_1_1(
                data["Relationship"]
            )
        )
    else:
        import typing

        out["relationship"] = typing.cast(
            "capo_acm.types.private_ca_certificate_authority_relationship.PrivateCaCertificateAuthorityRelationship",
            "",
        )
    return out
