"""Generated from Smithy shape ``com.amazonaws.workspacesweb#CertificateSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.certificate_principal
    import capo_workspaces_web.types.certificate_thumbprint
    import capo_workspaces_web.types.timestamp


class CertificateSummary(TypedDict, closed=True):
    thumbprint: NotRequired[
        "capo_workspaces_web.types.certificate_thumbprint.CertificateThumbprint"
    ]
    """<p>A hexadecimal identifier for the certificate.</p>"""
    subject: NotRequired[
        "capo_workspaces_web.types.certificate_principal.CertificatePrincipal"
    ]
    """<p>The entity the certificate belongs to.</p>"""
    issuer: NotRequired[
        "capo_workspaces_web.types.certificate_principal.CertificatePrincipal"
    ]
    """<p>The entity that issued the certificate.</p>"""
    not_valid_before: NotRequired["capo_workspaces_web.types.timestamp.Timestamp"]
    """<p>The certificate is not valid before this date.</p>"""
    not_valid_after: NotRequired["capo_workspaces_web.types.timestamp.Timestamp"]
    """<p>The certificate is not valid after this date.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CertificateSummary:
    out: CertificateSummary = {}  # type: ignore[typeddict-item]
    if data.get("thumbprint") is not None:
        out["thumbprint"] = data["thumbprint"]
    if data.get("subject") is not None:
        out["subject"] = data["subject"]
    if data.get("issuer") is not None:
        out["issuer"] = data["issuer"]
    if data.get("notValidBefore") is not None:
        import capo_workspaces_web.types.timestamp

        out["not_valid_before"] = capo_workspaces_web.types.timestamp._deserialize_json(
            data["notValidBefore"]
        )
    if data.get("notValidAfter") is not None:
        import capo_workspaces_web.types.timestamp

        out["not_valid_after"] = capo_workspaces_web.types.timestamp._deserialize_json(
            data["notValidAfter"]
        )
    return out
