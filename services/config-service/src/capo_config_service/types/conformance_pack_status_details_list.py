"""Generated from Smithy shape ``com.amazonaws.configservice#ConformancePackStatusDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.conformance_pack_status_detail

ConformancePackStatusDetailsList: TypeAlias = list[
    "capo_config_service.types.conformance_pack_status_detail.ConformancePackStatusDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConformancePackStatusDetailsList:
    import capo_config_service.types.conformance_pack_status_detail

    out: ConformancePackStatusDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.conformance_pack_status_detail._deserialize_aws_json_1_1(
                item
            )
        )
    return out
