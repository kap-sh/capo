"""Generated from Smithy shape ``com.amazonaws.appconfigdata#InvalidParameterMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfigdata.types.invalid_parameter_detail
    import capo_appconfigdata.types.string

InvalidParameterMap: TypeAlias = dict[
    "capo_appconfigdata.types.string.String",
    "capo_appconfigdata.types.invalid_parameter_detail.InvalidParameterDetail",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvalidParameterMap:
    out: InvalidParameterMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_appconfigdata.types.invalid_parameter_detail

        out[key] = capo_appconfigdata.types.invalid_parameter_detail._deserialize_json(
            value
        )
    return out
