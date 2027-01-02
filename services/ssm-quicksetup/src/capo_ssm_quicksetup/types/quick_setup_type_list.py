"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#QuickSetupTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_quicksetup.types.quick_setup_type_output

QuickSetupTypeList: TypeAlias = list[
    "capo_ssm_quicksetup.types.quick_setup_type_output.QuickSetupTypeOutput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QuickSetupTypeList:
    import capo_ssm_quicksetup.types.quick_setup_type_output

    out: QuickSetupTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm_quicksetup.types.quick_setup_type_output._deserialize_json(item)
        )
    return out
