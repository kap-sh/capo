"""Generated from Smithy shape ``com.amazonaws.workspacesweb#GetTrustStoreCertificateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.arn
    import capo_workspaces_web.types.certificate_thumbprint


class GetTrustStoreCertificateRequest(TypedDict, closed=True):
    trust_store_arn: "capo_workspaces_web.types.arn.ARN"
    """<p>The ARN of the trust store certificate.</p>"""
    thumbprint: "capo_workspaces_web.types.certificate_thumbprint.CertificateThumbprint"
    """<p>The thumbprint of the trust store certificate.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetTrustStoreCertificateRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetTrustStoreCertificateRequest:
    out: GetTrustStoreCertificateRequest = {}  # type: ignore[typeddict-item]
    if data.get("trustStoreArn") is not None:
        out["trust_store_arn"] = data["trustStoreArn"]
    else:
        out["trust_store_arn"] = ""
    if data.get("thumbprint") is not None:
        out["thumbprint"] = data["thumbprint"]
    else:
        out["thumbprint"] = ""
    return out
