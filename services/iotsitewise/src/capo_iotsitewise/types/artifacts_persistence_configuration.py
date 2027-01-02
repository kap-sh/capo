"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ArtifactsPersistenceConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.failed_execution_retention_in_hours


class ArtifactsPersistenceConfiguration(TypedDict, closed=True):
    failed_execution_retention_in_hours: "capo_iotsitewise.types.failed_execution_retention_in_hours.FailedExecutionRetentionInHours"
    """<p>The number of hours to retain artifacts from a failed pipeline execution. Specify 0 to delete artifacts when the execution fails.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ArtifactsPersistenceConfiguration) -> dict:
    out: dict = {}
    out["failedExecutionRetentionInHours"] = value[
        "failed_execution_retention_in_hours"
    ]
    return out


def _deserialize_json(data: dict) -> ArtifactsPersistenceConfiguration:
    out: ArtifactsPersistenceConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("failedExecutionRetentionInHours") is not None:
        out["failed_execution_retention_in_hours"] = data[
            "failedExecutionRetentionInHours"
        ]
    else:
        out["failed_execution_retention_in_hours"] = 0
    return out
