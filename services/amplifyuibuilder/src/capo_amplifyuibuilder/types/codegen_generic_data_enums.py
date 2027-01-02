"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#CodegenGenericDataEnums``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.codegen_generic_data_enum

CodegenGenericDataEnums: TypeAlias = dict[
    "str",
    "capo_amplifyuibuilder.types.codegen_generic_data_enum.CodegenGenericDataEnum",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: CodegenGenericDataEnums) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_amplifyuibuilder.types.codegen_generic_data_enum

        out[key] = (
            capo_amplifyuibuilder.types.codegen_generic_data_enum._serialize_json(value)
        )
    return out


def _deserialize_json(data: dict) -> CodegenGenericDataEnums:
    out: CodegenGenericDataEnums = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_amplifyuibuilder.types.codegen_generic_data_enum

        out[key] = (
            capo_amplifyuibuilder.types.codegen_generic_data_enum._deserialize_json(
                value
            )
        )
    return out
