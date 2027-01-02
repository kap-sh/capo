"""Generated from Smithy shape ``com.amazonaws.emrserverless#WorkerTypeSpecificationMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr_serverless.types.worker_type_specification
    import capo_emr_serverless.types.worker_type_string

WorkerTypeSpecificationMap: TypeAlias = dict[
    "capo_emr_serverless.types.worker_type_string.WorkerTypeString",
    "capo_emr_serverless.types.worker_type_specification.WorkerTypeSpecification",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkerTypeSpecificationMap:
    out: WorkerTypeSpecificationMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_emr_serverless.types.worker_type_specification

        out[key] = (
            capo_emr_serverless.types.worker_type_specification._deserialize_json(value)
        )
    return out
