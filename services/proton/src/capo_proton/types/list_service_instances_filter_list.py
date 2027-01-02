"""Generated from Smithy shape ``com.amazonaws.proton#ListServiceInstancesFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_proton.types.list_service_instances_filter

ListServiceInstancesFilterList: TypeAlias = list[
    "capo_proton.types.list_service_instances_filter.ListServiceInstancesFilter"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListServiceInstancesFilterList) -> list:
    import capo_proton.types.list_service_instances_filter

    out: list = []
    for item in value:
        out.append(
            capo_proton.types.list_service_instances_filter._serialize_aws_json_1_0(
                item
            )
        )
    return out
