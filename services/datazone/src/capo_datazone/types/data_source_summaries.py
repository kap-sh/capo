"""Generated from Smithy shape ``com.amazonaws.datazone#DataSourceSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.data_source_summary

DataSourceSummaries: TypeAlias = list[
    "capo_datazone.types.data_source_summary.DataSourceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataSourceSummaries:
    import capo_datazone.types.data_source_summary

    out: DataSourceSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.data_source_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: DataSourceSummaries) -> list[Any]:
    import capo_datazone.types.data_source_summary

    return [
        capo_datazone.types.data_source_summary._redact_sensitive(item)
        for item in value
    ]
