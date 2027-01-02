"""Generated from Smithy shape ``com.amazonaws.mgn#JobsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.job

JobsList: TypeAlias = list["capo_mgn.types.job.Job"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobsList:
    import capo_mgn.types.job

    out: JobsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.job._deserialize_json(item))
    return out


def _redact_sensitive(value: JobsList) -> list[Any]:
    import capo_mgn.types.job

    return [capo_mgn.types.job._redact_sensitive(item) for item in value]
