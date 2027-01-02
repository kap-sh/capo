"""Generated from Smithy shape ``com.amazonaws.mgn#SsmParameterStoreParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.ssm_parameter_store_parameter

SsmParameterStoreParameters: TypeAlias = list[
    "capo_mgn.types.ssm_parameter_store_parameter.SsmParameterStoreParameter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SsmParameterStoreParameters) -> list:
    import capo_mgn.types.ssm_parameter_store_parameter

    out: list = []
    for item in value:
        out.append(capo_mgn.types.ssm_parameter_store_parameter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SsmParameterStoreParameters:
    import capo_mgn.types.ssm_parameter_store_parameter

    out: SsmParameterStoreParameters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.ssm_parameter_store_parameter._deserialize_json(item))
    return out
