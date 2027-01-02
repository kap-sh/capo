"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#ExportDataFormats``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_discovery_service.types.export_data_format

ExportDataFormats: TypeAlias = list[
    "capo_application_discovery_service.types.export_data_format.ExportDataFormat"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExportDataFormats) -> list:
    import capo_application_discovery_service.types.export_data_format

    out: list = []
    for item in value:
        out.append(
            capo_application_discovery_service.types.export_data_format._serialize_aws_json_1_1(
                item
            )
        )
    return out
