"""Generated from Smithy shape ``com.amazonaws.glue#AssetFormInputMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.asset_form_input
    import capo_glue.types.asset_form_key

AssetFormInputMap: TypeAlias = dict[
    "capo_glue.types.asset_form_key.AssetFormKey",
    "capo_glue.types.asset_form_input.AssetFormInput",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: AssetFormInputMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_glue.types.asset_form_input

        out[key] = capo_glue.types.asset_form_input._serialize_aws_json_1_1(value)
    return out
