"""Generated from Smithy shape ``com.amazonaws.resiliencehub#DisruptionPolicy``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.disruption_type
    import capo_resiliencehub.types.failure_policy

DisruptionPolicy: TypeAlias = dict[
    "capo_resiliencehub.types.disruption_type.DisruptionType",
    "capo_resiliencehub.types.failure_policy.FailurePolicy",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: DisruptionPolicy) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_resiliencehub.types.disruption_type
        import capo_resiliencehub.types.failure_policy

        out[capo_resiliencehub.types.disruption_type._serialize_json(key)] = (
            capo_resiliencehub.types.failure_policy._serialize_json(value)
        )
    return out


def _deserialize_json(data: dict) -> DisruptionPolicy:
    out: DisruptionPolicy = {}
    for key, value in data.items():
        import capo_resiliencehub.types.disruption_type

        if value is None:
            continue
        import capo_resiliencehub.types.failure_policy

        out[capo_resiliencehub.types.disruption_type._deserialize_json(key)] = (
            capo_resiliencehub.types.failure_policy._deserialize_json(value)
        )
    return out
