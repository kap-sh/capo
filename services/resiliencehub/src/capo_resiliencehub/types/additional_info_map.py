"""Generated from Smithy shape ``com.amazonaws.resiliencehub#AdditionalInfoMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.additional_info_value_list
    import capo_resiliencehub.types.string128_without_whitespace

AdditionalInfoMap: TypeAlias = dict[
    "capo_resiliencehub.types.string128_without_whitespace.String128WithoutWhitespace",
    "capo_resiliencehub.types.additional_info_value_list.AdditionalInfoValueList",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: AdditionalInfoMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_resiliencehub.types.additional_info_value_list

        out[key] = capo_resiliencehub.types.additional_info_value_list._serialize_json(
            value
        )
    return out


def _deserialize_json(data: dict) -> AdditionalInfoMap:
    out: AdditionalInfoMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_resiliencehub.types.additional_info_value_list

        out[key] = (
            capo_resiliencehub.types.additional_info_value_list._deserialize_json(value)
        )
    return out
