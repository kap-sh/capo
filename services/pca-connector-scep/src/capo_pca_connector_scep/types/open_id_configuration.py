"""Generated from Smithy shape ``com.amazonaws.pcaconnectorscep#OpenIdConfiguration``."""

from typing_extensions import NotRequired, TypedDict


class OpenIdConfiguration(TypedDict, closed=True):
    issuer: NotRequired["str"]
    """<p>The issuer value to copy into your Microsoft Entra app registration's OIDC.</p>"""
    subject: NotRequired["str"]
    """<p>The subject value to copy into your Microsoft Entra app registration's OIDC.</p>"""
    audience: NotRequired["str"]
    """<p>The audience value to copy into your Microsoft Entra app registration's OIDC.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OpenIdConfiguration:
    out: OpenIdConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Issuer") is not None:
        out["issuer"] = data["Issuer"]
    if data.get("Subject") is not None:
        out["subject"] = data["Subject"]
    if data.get("Audience") is not None:
        out["audience"] = data["Audience"]
    return out
