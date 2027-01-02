"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#ExportsInfo``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_discovery_service.types.export_info

ExportsInfo: TypeAlias = list[
    "capo_application_discovery_service.types.export_info.ExportInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ExportsInfo:
    import capo_application_discovery_service.types.export_info

    out: ExportsInfo = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_discovery_service.types.export_info._deserialize_aws_json_1_1(
                item
            )
        )
    return out
