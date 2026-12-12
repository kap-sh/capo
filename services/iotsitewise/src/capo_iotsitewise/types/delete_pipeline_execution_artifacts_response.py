"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DeletePipelineExecutionArtifactsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.artifacts_persistence_status


class DeletePipelineExecutionArtifactsResponse(TypedDict, closed=True):
    artifacts_persistence_status: (
        "capo_iotsitewise.types.artifacts_persistence_status.ArtifactsPersistenceStatus"
    )
    """<p>The deletion status of the pipeline execution's retained artifacts. Can only be DELETING or DELETED.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeletePipelineExecutionArtifactsResponse) -> dict:
    out: dict = {}
    import capo_iotsitewise.types.artifacts_persistence_status

    out["artifactsPersistenceStatus"] = (
        capo_iotsitewise.types.artifacts_persistence_status.serialize_json(
            value["artifacts_persistence_status"]
        )
    )
    return out


def deserialize_json(data: dict) -> DeletePipelineExecutionArtifactsResponse:
    out: DeletePipelineExecutionArtifactsResponse = {}  # type: ignore[typeddict-item]
    if data.get("artifactsPersistenceStatus") is not None:
        import capo_iotsitewise.types.artifacts_persistence_status

        out["artifacts_persistence_status"] = (
            capo_iotsitewise.types.artifacts_persistence_status.deserialize_json(
                data["artifactsPersistenceStatus"]
            )
        )
    else:
        import typing

        out["artifacts_persistence_status"] = typing.cast(
            "capo_iotsitewise.types.artifacts_persistence_status.ArtifactsPersistenceStatus",
            "",
        )
    return out
