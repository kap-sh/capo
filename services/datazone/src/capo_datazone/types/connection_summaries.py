"""Generated from Smithy shape ``com.amazonaws.datazone#ConnectionSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.connection_summary

ConnectionSummaries: TypeAlias = list[
    "capo_datazone.types.connection_summary.ConnectionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConnectionSummaries:
    import capo_datazone.types.connection_summary

    out: ConnectionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.connection_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: ConnectionSummaries) -> list[Any]:
    import capo_datazone.types.connection_summary

    return [
        capo_datazone.types.connection_summary._redact_sensitive(item) for item in value
    ]
