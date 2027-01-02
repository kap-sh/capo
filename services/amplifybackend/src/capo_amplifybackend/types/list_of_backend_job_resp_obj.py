"""Generated from Smithy shape ``com.amazonaws.amplifybackend#ListOfBackendJobRespObj``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifybackend.types.backend_job_resp_obj

ListOfBackendJobRespObj: TypeAlias = list[
    "capo_amplifybackend.types.backend_job_resp_obj.BackendJobRespObj"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfBackendJobRespObj:
    import capo_amplifybackend.types.backend_job_resp_obj

    out: ListOfBackendJobRespObj = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifybackend.types.backend_job_resp_obj._deserialize_json(item)
        )
    return out
