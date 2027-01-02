"""Generated from Smithy shape ``com.amazonaws.glue#AssetTypeFormOutputMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.asset_type_form_key
    import capo_glue.types.asset_type_form_output

AssetTypeFormOutputMap: TypeAlias = dict[
    "capo_glue.types.asset_type_form_key.AssetTypeFormKey",
    "capo_glue.types.asset_type_form_output.AssetTypeFormOutput",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AssetTypeFormOutputMap:
    out: AssetTypeFormOutputMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_glue.types.asset_type_form_output

        out[key] = capo_glue.types.asset_type_form_output._deserialize_aws_json_1_1(
            value
        )
    return out
