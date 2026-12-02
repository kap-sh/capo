"""Generated from Smithy shape ``com.amazonaws.acm#PrivateCaRevocationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.private_ca_crl_configuration
    import capo_acm.types.private_ca_ocsp_configuration


class PrivateCaRevocationConfiguration(TypedDict, closed=True):
    crl_configuration: NotRequired[
        "capo_acm.types.private_ca_crl_configuration.PrivateCaCrlConfiguration"
    ]
    """The certificate revocation list (CRL) the certificate authority maintains, if any."""
    ocsp_configuration: NotRequired[
        "capo_acm.types.private_ca_ocsp_configuration.PrivateCaOcspConfiguration"
    ]
    """The Online Certificate Status Protocol (OCSP) support the certificate authority provides, if any."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PrivateCaRevocationConfiguration) -> dict:
    out: dict = {}
    if "crl_configuration" in value:
        import capo_acm.types.private_ca_crl_configuration

        out["CrlConfiguration"] = (
            capo_acm.types.private_ca_crl_configuration.serialize_aws_json_1_1(
                value["crl_configuration"]
            )
        )
    if "ocsp_configuration" in value:
        import capo_acm.types.private_ca_ocsp_configuration

        out["OcspConfiguration"] = (
            capo_acm.types.private_ca_ocsp_configuration.serialize_aws_json_1_1(
                value["ocsp_configuration"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> PrivateCaRevocationConfiguration:
    out: PrivateCaRevocationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("CrlConfiguration") is not None:
        import capo_acm.types.private_ca_crl_configuration

        out["crl_configuration"] = (
            capo_acm.types.private_ca_crl_configuration.deserialize_aws_json_1_1(
                data["CrlConfiguration"]
            )
        )
    if data.get("OcspConfiguration") is not None:
        import capo_acm.types.private_ca_ocsp_configuration

        out["ocsp_configuration"] = (
            capo_acm.types.private_ca_ocsp_configuration.deserialize_aws_json_1_1(
                data["OcspConfiguration"]
            )
        )
    return out
