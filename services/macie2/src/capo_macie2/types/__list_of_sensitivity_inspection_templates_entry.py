"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfSensitivityInspectionTemplatesEntry``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.sensitivity_inspection_templates_entry

__listOfSensitivityInspectionTemplatesEntry: TypeAlias = list[
    "capo_macie2.types.sensitivity_inspection_templates_entry.SensitivityInspectionTemplatesEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfSensitivityInspectionTemplatesEntry:
    import capo_macie2.types.sensitivity_inspection_templates_entry

    out: __listOfSensitivityInspectionTemplatesEntry = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_macie2.types.sensitivity_inspection_templates_entry._deserialize_json(
                item
            )
        )
    return out
