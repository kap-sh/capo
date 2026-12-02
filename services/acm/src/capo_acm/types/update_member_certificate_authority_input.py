"""Generated from Smithy shape ``com.amazonaws.acm#UpdateMemberCertificateAuthorityInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.member_certificate_authority_arn
    import capo_acm.types.private_ca_certificate_authority_status
    import capo_acm.types.private_ca_revocation_configuration


class UpdateMemberCertificateAuthorityInput(TypedDict, closed=True):
    certificate_authority_arn: (
        "capo_acm.types.member_certificate_authority_arn.MemberCertificateAuthorityArn"
    )
    """The ARN of the certificate authority to update."""
    status: NotRequired[
        "capo_acm.types.private_ca_certificate_authority_status.PrivateCaCertificateAuthorityStatus"
    ]
    """The status to set. If you omit it, the status is unchanged. AWS Private Certificate Authority (AWS Private CA) decides which values it accepts; see UpdateCertificateAuthority in the AWS Private CA API Reference."""
    revocation_configuration: NotRequired[
        "capo_acm.types.private_ca_revocation_configuration.PrivateCaRevocationConfiguration"
    ]
    """The revocation configuration to set. If you omit it, the configuration is unchanged."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateMemberCertificateAuthorityInput) -> dict:
    out: dict = {}
    out["CertificateAuthorityArn"] = value["certificate_authority_arn"]
    if "status" in value:
        import capo_acm.types.private_ca_certificate_authority_status

        out["Status"] = (
            capo_acm.types.private_ca_certificate_authority_status.serialize_aws_json_1_1(
                value["status"]
            )
        )
    if "revocation_configuration" in value:
        import capo_acm.types.private_ca_revocation_configuration

        out["RevocationConfiguration"] = (
            capo_acm.types.private_ca_revocation_configuration.serialize_aws_json_1_1(
                value["revocation_configuration"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateMemberCertificateAuthorityInput:
    out: UpdateMemberCertificateAuthorityInput = {}  # type: ignore[typeddict-item]
    if data.get("CertificateAuthorityArn") is not None:
        out["certificate_authority_arn"] = data["CertificateAuthorityArn"]
    else:
        out["certificate_authority_arn"] = ""
    if data.get("Status") is not None:
        import capo_acm.types.private_ca_certificate_authority_status

        out["status"] = (
            capo_acm.types.private_ca_certificate_authority_status.deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("RevocationConfiguration") is not None:
        import capo_acm.types.private_ca_revocation_configuration

        out["revocation_configuration"] = (
            capo_acm.types.private_ca_revocation_configuration.deserialize_aws_json_1_1(
                data["RevocationConfiguration"]
            )
        )
    return out
