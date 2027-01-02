"""Generated from Smithy shape ``com.amazonaws.bedrock#ValidityTerm``."""

from typing_extensions import NotRequired, TypedDict


class ValidityTerm(TypedDict, closed=True):
    agreement_duration: NotRequired["str"]
    """<p>Describes the agreement duration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ValidityTerm:
    out: ValidityTerm = {}  # type: ignore[typeddict-item]
    if data.get("agreementDuration") is not None:
        out["agreement_duration"] = data["agreementDuration"]
    return out
