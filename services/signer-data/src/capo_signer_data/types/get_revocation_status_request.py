"""Generated from Smithy shape ``com.amazonaws.signerdata#GetRevocationStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_signer_data.types.arn
    import capo_signer_data.types.certificate_hashes
    import capo_signer_data.types.platform_id


class GetRevocationStatusRequest(TypedDict, closed=True):
    signature_timestamp: "datetime.datetime"
    """<p>The timestamp when the artifact was signed, in ISO 8601 format.</p>"""
    platform_id: "capo_signer_data.types.platform_id.PlatformId"
    """<p>The platform identifier for the signing platform used.</p>"""
    profile_version_arn: "capo_signer_data.types.arn.Arn"
    """<p>The ARN of the signing profile version used to sign the artifact.</p>"""
    job_arn: "capo_signer_data.types.arn.Arn"
    """<p>The ARN of the signing job that produced the signature.</p>"""
    certificate_hashes: "capo_signer_data.types.certificate_hashes.CertificateHashes"
    """<p>List of certificate hashes to check for revocation.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetRevocationStatusRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetRevocationStatusRequest:
    out: GetRevocationStatusRequest = {}  # type: ignore[typeddict-item]
    if data.get("signatureTimestamp") is not None:
        import capo_signer_data.types._prelude.timestamp

        out["signature_timestamp"] = (
            capo_signer_data.types._prelude.timestamp.deserialize_json(
                data["signatureTimestamp"]
            )
        )
    else:
        import datetime

        out["signature_timestamp"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("platformId") is not None:
        out["platform_id"] = data["platformId"]
    else:
        out["platform_id"] = ""
    if data.get("profileVersionArn") is not None:
        out["profile_version_arn"] = data["profileVersionArn"]
    else:
        out["profile_version_arn"] = ""
    if data.get("jobArn") is not None:
        out["job_arn"] = data["jobArn"]
    else:
        out["job_arn"] = ""
    if data.get("certificateHashes") is not None:
        import capo_signer_data.types.certificate_hashes

        out["certificate_hashes"] = (
            capo_signer_data.types.certificate_hashes.deserialize_json(
                data["certificateHashes"]
            )
        )
    else:
        out["certificate_hashes"] = []
    return out
