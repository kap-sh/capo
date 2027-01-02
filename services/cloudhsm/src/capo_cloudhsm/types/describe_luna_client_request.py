"""Generated from Smithy shape ``com.amazonaws.cloudhsm#DescribeLunaClientRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm.types.certificate_fingerprint
    import capo_cloudhsm.types.client_arn


class DescribeLunaClientRequest(TypedDict, closed=True):
    client_arn: NotRequired["capo_cloudhsm.types.client_arn.ClientArn"]
    """<p>The ARN of the client.</p>"""
    certificate_fingerprint: NotRequired[
        "capo_cloudhsm.types.certificate_fingerprint.CertificateFingerprint"
    ]
    """<p>The certificate fingerprint.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeLunaClientRequest) -> dict:
    out: dict = {}
    if "client_arn" in value:
        out["ClientArn"] = value["client_arn"]
    if "certificate_fingerprint" in value:
        out["CertificateFingerprint"] = value["certificate_fingerprint"]
    return out
