"""Generated from Smithy shape ``com.amazonaws.codedeploy#TargetFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codedeploy.types.filter_value_list
    import capo_codedeploy.types.target_filter_name

TargetFilters: TypeAlias = dict[
    "capo_codedeploy.types.target_filter_name.TargetFilterName",
    "capo_codedeploy.types.filter_value_list.FilterValueList",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: TargetFilters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_codedeploy.types.filter_value_list
        import capo_codedeploy.types.target_filter_name

        out[capo_codedeploy.types.target_filter_name._serialize_aws_json_1_1(key)] = (
            capo_codedeploy.types.filter_value_list._serialize_aws_json_1_1(value)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(input_to_serialize: TargetFilters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_codedeploy.types.filter_value_list
        import capo_codedeploy.types.target_filter_name

        out[capo_codedeploy.types.target_filter_name._serialize_cbor(key)] = (
            capo_codedeploy.types.filter_value_list._serialize_cbor(value)
        )
    return out
