"""Generated from Smithy shape ``com.amazonaws.emrserverless#Sessions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr_serverless.types.session_summary

Sessions: TypeAlias = list["capo_emr_serverless.types.session_summary.SessionSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Sessions:
    import capo_emr_serverless.types.session_summary

    out: Sessions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr_serverless.types.session_summary._deserialize_json(item))
    return out
