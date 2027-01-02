"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#IngestConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs_realtime.types.ingest_configuration_summary

IngestConfigurationList: TypeAlias = list[
    "capo_ivs_realtime.types.ingest_configuration_summary.IngestConfigurationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IngestConfigurationList:
    import capo_ivs_realtime.types.ingest_configuration_summary

    out: IngestConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ivs_realtime.types.ingest_configuration_summary._deserialize_json(item)
        )
    return out
