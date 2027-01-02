"""Generated from Smithy shape ``com.amazonaws.configservice#ConformancePackTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.conformance_pack_type

ConformancePackTypeList: TypeAlias = list[
    "capo_config_service.types.conformance_pack_type.ConformancePackType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConformancePackTypeList) -> list:
    import capo_config_service.types.conformance_pack_type

    out: list = []
    for item in value:
        out.append(
            capo_config_service.types.conformance_pack_type._serialize_aws_json_1_1(
                item
            )
        )
    return out
