"""Generated from Smithy shape ``com.amazonaws.dataexchange#ListOfJobError``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dataexchange.types.job_error

ListOfJobError: TypeAlias = list["capo_dataexchange.types.job_error.JobError"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfJobError:
    import capo_dataexchange.types.job_error

    out: ListOfJobError = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dataexchange.types.job_error._deserialize_json(item))
    return out
