"""Generated from Smithy shape ``com.amazonaws.cleanrooms#IntermediateTableComputeConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cleanrooms.errors import SerializationError
from capo_cleanrooms.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cleanrooms.types.protected_job_compute_configuration
    import capo_cleanrooms.types.worker_compute_configuration


class IntermediateTableComputeConfigurationQueryComputeConfigurationMember(
    TypedDict, closed=True
):
    queryComputeConfiguration: (
        "capo_cleanrooms.types.worker_compute_configuration.WorkerComputeConfiguration"
    )


class IntermediateTableComputeConfigurationJobComputeConfigurationMember(
    TypedDict, closed=True
):
    jobComputeConfiguration: "capo_cleanrooms.types.protected_job_compute_configuration.ProtectedJobComputeConfiguration"


IntermediateTableComputeConfiguration: TypeAlias = (
    IntermediateTableComputeConfigurationQueryComputeConfigurationMember
    | IntermediateTableComputeConfigurationJobComputeConfigurationMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: IntermediateTableComputeConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IntermediateTableComputeConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "queryComputeConfiguration" in value:
        import capo_cleanrooms.types.worker_compute_configuration

        return {
            "queryComputeConfiguration": capo_cleanrooms.types.worker_compute_configuration._serialize_json(
                value["queryComputeConfiguration"]
            )
        }
    elif "jobComputeConfiguration" in value:
        import capo_cleanrooms.types.protected_job_compute_configuration

        return {
            "jobComputeConfiguration": capo_cleanrooms.types.protected_job_compute_configuration._serialize_json(
                value["jobComputeConfiguration"]
            )
        }
    else:
        raise SerializationError(
            "IntermediateTableComputeConfiguration: no variant present"
        )
