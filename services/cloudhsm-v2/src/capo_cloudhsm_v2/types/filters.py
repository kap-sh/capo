"""Generated from Smithy shape ``com.amazonaws.cloudhsmv2#Filters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudhsm_v2.types.field
    import capo_cloudhsm_v2.types.strings

Filters: TypeAlias = dict[
    "capo_cloudhsm_v2.types.field.Field", "capo_cloudhsm_v2.types.strings.Strings"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: Filters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_cloudhsm_v2.types.strings

        out[key] = capo_cloudhsm_v2.types.strings._serialize_aws_json_1_1(value)
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(input_to_serialize: Filters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_cloudhsm_v2.types.strings

        out[key] = capo_cloudhsm_v2.types.strings._serialize_cbor(value)
    return out
