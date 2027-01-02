"""Generated from Smithy shape ``com.amazonaws.iot#CodeSigningCertificateChain``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.certificate_name
    import capo_iot.types.inline_document


class CodeSigningCertificateChain(TypedDict, closed=True):
    certificate_name: NotRequired["capo_iot.types.certificate_name.CertificateName"]
    """<p>The name of the certificate.</p>"""
    inline_document: NotRequired["capo_iot.types.inline_document.InlineDocument"]
    """<p>A base64 encoded binary representation of the code signing certificate chain.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CodeSigningCertificateChain) -> dict:
    out: dict = {}
    if "certificate_name" in value:
        out["certificateName"] = value["certificate_name"]
    if "inline_document" in value:
        out["inlineDocument"] = value["inline_document"]
    return out


def _deserialize_json(data: dict) -> CodeSigningCertificateChain:
    out: CodeSigningCertificateChain = {}  # type: ignore[typeddict-item]
    if data.get("certificateName") is not None:
        out["certificate_name"] = data["certificateName"]
    if data.get("inlineDocument") is not None:
        out["inline_document"] = data["inlineDocument"]
    return out
