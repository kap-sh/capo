"""Generated from Smithy shape ``com.amazonaws.mgn#SsmDocumentParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.ssm_document_parameter_name
    import capo_mgn.types.ssm_parameter_store_parameters

SsmDocumentParameters: TypeAlias = dict[
    "capo_mgn.types.ssm_document_parameter_name.SsmDocumentParameterName",
    "capo_mgn.types.ssm_parameter_store_parameters.SsmParameterStoreParameters",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: SsmDocumentParameters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_mgn.types.ssm_parameter_store_parameters

        out[key] = capo_mgn.types.ssm_parameter_store_parameters._serialize_json(value)
    return out


def _deserialize_json(data: dict) -> SsmDocumentParameters:
    out: SsmDocumentParameters = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_mgn.types.ssm_parameter_store_parameters

        out[key] = capo_mgn.types.ssm_parameter_store_parameters._deserialize_json(
            value
        )
    return out
