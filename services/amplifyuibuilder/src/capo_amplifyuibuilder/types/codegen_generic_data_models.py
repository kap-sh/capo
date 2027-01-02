"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#CodegenGenericDataModels``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.codegen_generic_data_model

CodegenGenericDataModels: TypeAlias = dict[
    "str",
    "capo_amplifyuibuilder.types.codegen_generic_data_model.CodegenGenericDataModel",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: CodegenGenericDataModels) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_amplifyuibuilder.types.codegen_generic_data_model

        out[key] = (
            capo_amplifyuibuilder.types.codegen_generic_data_model._serialize_json(
                value
            )
        )
    return out


def _deserialize_json(data: dict) -> CodegenGenericDataModels:
    out: CodegenGenericDataModels = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_amplifyuibuilder.types.codegen_generic_data_model

        out[key] = (
            capo_amplifyuibuilder.types.codegen_generic_data_model._deserialize_json(
                value
            )
        )
    return out
