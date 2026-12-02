"""Generated from Smithy shape ``com.amazonaws.assurance#PutEvidenceOutput``."""

from typing_extensions import TypedDict


class PutEvidenceOutput(TypedDict, closed=True):
    evidence_id: "str"
    """<p>The unique identifier of the evidence item.</p>"""
    version: "int"
    """<p>The version number of the evidence.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PutEvidenceOutput) -> dict:
    out: dict = {}
    out["evidenceId"] = value["evidence_id"]
    out["version"] = value["version"]
    return out


def deserialize_cbor(data: dict) -> PutEvidenceOutput:
    out: PutEvidenceOutput = {}  # type: ignore[typeddict-item]
    if data.get("evidenceId") is not None:
        out["evidence_id"] = data["evidenceId"]
    else:
        out["evidence_id"] = ""
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = 0
    return out
