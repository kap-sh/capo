"""Generated from Smithy shape ``com.amazonaws.auditmanager#EvidenceAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.evidence_attribute_key
    import capo_auditmanager.types.evidence_attribute_value

EvidenceAttributes: TypeAlias = dict[
    "capo_auditmanager.types.evidence_attribute_key.EvidenceAttributeKey",
    "capo_auditmanager.types.evidence_attribute_value.EvidenceAttributeValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EvidenceAttributes:
    out: EvidenceAttributes = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
