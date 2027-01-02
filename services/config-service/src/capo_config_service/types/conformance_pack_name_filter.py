"""Generated from Smithy shape ``com.amazonaws.configservice#ConformancePackNameFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.conformance_pack_name

ConformancePackNameFilter: TypeAlias = list[
    "capo_config_service.types.conformance_pack_name.ConformancePackName"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConformancePackNameFilter) -> list:
    return list(value)
