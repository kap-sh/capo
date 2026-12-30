"""Generated from Smithy shape ``com.amazonaws.batch#ServiceEnvironmentDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.service_environment_detail

ServiceEnvironmentDetailList: TypeAlias = list[
    "capo_batch.types.service_environment_detail.ServiceEnvironmentDetail"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ServiceEnvironmentDetailList:
    import capo_batch.types.service_environment_detail

    out: ServiceEnvironmentDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.service_environment_detail.deserialize_json(item))
    return out
