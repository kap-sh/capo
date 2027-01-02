"""Generated from Smithy shape ``com.amazonaws.cleanrooms#DifferentialPrivacySensitivityParametersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.differential_privacy_sensitivity_parameters

DifferentialPrivacySensitivityParametersList: TypeAlias = list[
    "capo_cleanrooms.types.differential_privacy_sensitivity_parameters.DifferentialPrivacySensitivityParameters"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DifferentialPrivacySensitivityParametersList:
    import capo_cleanrooms.types.differential_privacy_sensitivity_parameters

    out: DifferentialPrivacySensitivityParametersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.differential_privacy_sensitivity_parameters._deserialize_json(
                item
            )
        )
    return out
