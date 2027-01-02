"""Generated from Smithy shape ``com.amazonaws.frauddetector#VariableEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.variable_entry

VariableEntryList: TypeAlias = list[
    "capo_frauddetector.types.variable_entry.VariableEntry"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: VariableEntryList) -> list:
    import capo_frauddetector.types.variable_entry

    out: list = []
    for item in value:
        out.append(
            capo_frauddetector.types.variable_entry._serialize_aws_json_1_1(item)
        )
    return out
