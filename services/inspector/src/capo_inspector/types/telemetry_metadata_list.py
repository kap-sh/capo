"""Generated from Smithy shape ``com.amazonaws.inspector#TelemetryMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.telemetry_metadata

TelemetryMetadataList: TypeAlias = list[
    "capo_inspector.types.telemetry_metadata.TelemetryMetadata"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TelemetryMetadataList:
    import capo_inspector.types.telemetry_metadata

    out: TelemetryMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_inspector.types.telemetry_metadata._deserialize_aws_json_1_1(item)
        )
    return out
