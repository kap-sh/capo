"""Generated from Smithy shape ``com.amazonaws.emrcontainers#Certificate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.acm_cert_arn
    import capo_emr_containers.types.base64_encoded


class Certificate(TypedDict, closed=True):
    certificate_arn: NotRequired["capo_emr_containers.types.acm_cert_arn.ACMCertArn"]
    """<p>The ARN of the certificate generated for managed endpoint.</p>"""
    certificate_data: NotRequired[
        "capo_emr_containers.types.base64_encoded.Base64Encoded"
    ]
    """<p>The base64 encoded PEM certificate data generated for managed endpoint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Certificate:
    out: Certificate = {}  # type: ignore[typeddict-item]
    if data.get("certificateArn") is not None:
        out["certificate_arn"] = data["certificateArn"]
    if data.get("certificateData") is not None:
        out["certificate_data"] = data["certificateData"]
    return out
