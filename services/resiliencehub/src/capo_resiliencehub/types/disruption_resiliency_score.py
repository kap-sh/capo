"""Generated from Smithy shape ``com.amazonaws.resiliencehub#DisruptionResiliencyScore``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.disruption_type
    import capo_resiliencehub.types.double

DisruptionResiliencyScore: TypeAlias = dict[
    "capo_resiliencehub.types.disruption_type.DisruptionType",
    "capo_resiliencehub.types.double.Double",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisruptionResiliencyScore:
    out: DisruptionResiliencyScore = {}
    for key, value in data.items():
        import capo_resiliencehub.types.disruption_type

        if value is None:
            continue
        out[capo_resiliencehub.types.disruption_type._deserialize_json(key)] = float(
            value
        )
    return out
