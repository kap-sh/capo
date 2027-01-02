"""Generated from Smithy shape ``com.amazonaws.configservice#ConformancePackDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.conformance_pack_detail

ConformancePackDetailList: TypeAlias = list[
    "capo_config_service.types.conformance_pack_detail.ConformancePackDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConformancePackDetailList:
    import capo_config_service.types.conformance_pack_detail

    out: ConformancePackDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.conformance_pack_detail._deserialize_aws_json_1_1(
                item
            )
        )
    return out
