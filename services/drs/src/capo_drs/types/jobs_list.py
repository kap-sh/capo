"""Generated from Smithy shape ``com.amazonaws.drs#JobsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.job

JobsList: TypeAlias = list["capo_drs.types.job.Job"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobsList:
    import capo_drs.types.job

    out: JobsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_drs.types.job._deserialize_json(item))
    return out


def _redact_sensitive(value: JobsList) -> list[Any]:
    import capo_drs.types.job

    return [capo_drs.types.job._redact_sensitive(item) for item in value]
