"""Generated from Smithy shape ``com.amazonaws.assurance#GetEvidenceContentOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.evidence_content
    import capo_assurance.types.evidence_title


class GetEvidenceContentOutput(TypedDict, closed=True):
    content: "capo_assurance.types.evidence_content.EvidenceContent"
    """<p>The evidence file content.</p>"""
    content_type: "str"
    """<p>The MIME type of the content.</p>"""
    title: "capo_assurance.types.evidence_title.EvidenceTitle"
    """<p>The title of the evidence.</p>"""
    checksum: NotRequired["str"]
    """<p>The checksum of the evidence content. Uploaded and Amazon S3 evidence use SHA-256. GitHub evidence uses SHA-1, because GitHub reports content hashes only in SHA-1.</p>"""
    version: "int"
    """<p>The version number of the evidence that the content belongs to.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetEvidenceContentOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.evidence_content

    out["content"] = capo_assurance.types.evidence_content.serialize_cbor(
        value["content"]
    )
    out["contentType"] = value["content_type"]
    out["title"] = value["title"]
    if "checksum" in value:
        out["checksum"] = value["checksum"]
    out["version"] = value["version"]
    return out


def deserialize_cbor(data: dict) -> GetEvidenceContentOutput:
    out: GetEvidenceContentOutput = {}  # type: ignore[typeddict-item]
    if data.get("content") is not None:
        import capo_assurance.types.evidence_content

        out["content"] = capo_assurance.types.evidence_content.deserialize_cbor(
            data["content"]
        )
    else:
        out["content"] = b""
    if data.get("contentType") is not None:
        out["content_type"] = data["contentType"]
    else:
        out["content_type"] = ""
    if data.get("title") is not None:
        out["title"] = data["title"]
    else:
        out["title"] = ""
    if data.get("checksum") is not None:
        out["checksum"] = data["checksum"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = 0
    return out


def redact_sensitive(value: GetEvidenceContentOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "content" in value:
        out["content"] = "*** Sensitive Data Redacted ***"
    if "title" in value:
        out["title"] = "*** Sensitive Data Redacted ***"
    return out
