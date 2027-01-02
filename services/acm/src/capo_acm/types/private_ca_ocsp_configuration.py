"""Generated from Smithy shape ``com.amazonaws.acm#PrivateCaOcspConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.private_ca_boolean


class PrivateCaOcspConfiguration(TypedDict, closed=True):
    enabled: "capo_acm.types.private_ca_boolean.PrivateCaBoolean"
    """Whether the certificate authority answers OCSP requests."""
    ocsp_custom_cname: NotRequired["str"]
    """A DNS name that certificates name as the OCSP responder in place of the AWS Private CA endpoint."""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PrivateCaOcspConfiguration) -> dict:
    out: dict = {}
    out["Enabled"] = value["enabled"]
    if "ocsp_custom_cname" in value:
        out["OcspCustomCname"] = value["ocsp_custom_cname"]
    return out
