"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#CodegenGenericDataFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.codegen_generic_data_field

CodegenGenericDataFields: TypeAlias = dict[
    "str",
    "capo_amplifyuibuilder.types.codegen_generic_data_field.CodegenGenericDataField",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: CodegenGenericDataFields) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_amplifyuibuilder.types.codegen_generic_data_field

        out[key] = (
            capo_amplifyuibuilder.types.codegen_generic_data_field._serialize_json(
                value
            )
        )
    return out


def _deserialize_json(data: dict) -> CodegenGenericDataFields:
    out: CodegenGenericDataFields = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_amplifyuibuilder.types.codegen_generic_data_field

        out[key] = (
            capo_amplifyuibuilder.types.codegen_generic_data_field._deserialize_json(
                value
            )
        )
    return out
