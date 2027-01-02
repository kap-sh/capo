"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#ExportFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_discovery_service.types.export_filter

ExportFilters: TypeAlias = list[
    "capo_application_discovery_service.types.export_filter.ExportFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExportFilters) -> list:
    import capo_application_discovery_service.types.export_filter

    out: list = []
    for item in value:
        out.append(
            capo_application_discovery_service.types.export_filter._serialize_aws_json_1_1(
                item
            )
        )
    return out
