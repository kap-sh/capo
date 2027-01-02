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
def _serialize_json(value: GetTrustStoreCertificateRequest) -> dict:
    out: dict = {}
    return out
