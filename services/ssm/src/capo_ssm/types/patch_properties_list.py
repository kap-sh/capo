"""Generated from Smithy shape ``com.amazonaws.ssm#PatchPropertiesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.patch_property_entry

PatchPropertiesList: TypeAlias = list[
    "capo_ssm.types.patch_property_entry.PatchPropertyEntry"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PatchPropertiesList:
    import capo_ssm.types.patch_property_entry

    out: PatchPropertiesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.patch_property_entry._deserialize_aws_json_1_1(item))
    return out
