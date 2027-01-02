"""Generated from Smithy shape ``com.amazonaws.configservice#ConformancePackInputParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.conformance_pack_input_parameter

ConformancePackInputParameters: TypeAlias = list[
    "capo_config_service.types.conformance_pack_input_parameter.ConformancePackInputParameter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConformancePackInputParameters) -> list:
    import capo_config_service.types.conformance_pack_input_parameter

    out: list = []
    for item in value:
        out.append(
            capo_config_service.types.conformance_pack_input_parameter._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ConformancePackInputParameters:
    import capo_config_service.types.conformance_pack_input_parameter

    out: ConformancePackInputParameters = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.conformance_pack_input_parameter._deserialize_aws_json_1_1(
                item
            )
        )
    return out
