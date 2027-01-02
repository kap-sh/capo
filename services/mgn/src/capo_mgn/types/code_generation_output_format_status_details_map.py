"""Generated from Smithy shape ``com.amazonaws.mgn#CodeGenerationOutputFormatStatusDetailsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.code_generation_output_format_status_details
    import capo_mgn.types.code_generation_output_format_type

CodeGenerationOutputFormatStatusDetailsMap: TypeAlias = dict[
    "capo_mgn.types.code_generation_output_format_type.CodeGenerationOutputFormatType",
    "capo_mgn.types.code_generation_output_format_status_details.CodeGenerationOutputFormatStatusDetails",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CodeGenerationOutputFormatStatusDetailsMap:
    out: CodeGenerationOutputFormatStatusDetailsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_mgn.types.code_generation_output_format_status_details

        out[key] = (
            capo_mgn.types.code_generation_output_format_status_details._deserialize_json(
                value
            )
        )
    return out
