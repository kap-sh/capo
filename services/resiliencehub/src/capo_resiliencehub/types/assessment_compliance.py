"""Generated from Smithy shape ``com.amazonaws.resiliencehub#AssessmentCompliance``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.disruption_compliance
    import capo_resiliencehub.types.disruption_type

AssessmentCompliance: TypeAlias = dict[
    "capo_resiliencehub.types.disruption_type.DisruptionType",
    "capo_resiliencehub.types.disruption_compliance.DisruptionCompliance",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssessmentCompliance:
    out: AssessmentCompliance = {}
    for key, value in data.items():
        import capo_resiliencehub.types.disruption_type

        if value is None:
            continue
        import capo_resiliencehub.types.disruption_compliance

        out[capo_resiliencehub.types.disruption_type._deserialize_json(key)] = (
            capo_resiliencehub.types.disruption_compliance._deserialize_json(value)
        )
    return out
