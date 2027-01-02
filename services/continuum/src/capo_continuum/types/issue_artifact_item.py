"""Generated from Smithy shape ``com.amazonaws.continuum#IssueArtifactItem``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_continuum.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.issue_artifact_id
    import capo_continuum.types.issue_artifact_media_type
    import capo_continuum.types.issue_artifact_producer_summary
    import capo_continuum.types.issue_artifact_type


class IssueArtifactItem(TypedDict, closed=True):
    artifact_id: "capo_continuum.types.issue_artifact_id.IssueArtifactId"
    """<p>The identifier of the artifact.</p>"""
    artifact_type: "capo_continuum.types.issue_artifact_type.IssueArtifactType"
    """<p>The artifact Type.</p>"""
    media_type: "capo_continuum.types.issue_artifact_media_type.IssueArtifactMediaType"
    """<p>The media Type.</p>"""
    producer: "capo_continuum.types.issue_artifact_producer_summary.IssueArtifactProducerSummary"
    """<p>The producer.</p>"""
    content_size_bytes: "int"
    """<p>The content Size Bytes.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the resource was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IssueArtifactItem:
    out: IssueArtifactItem = {}  # type: ignore[typeddict-item]
    if data.get("artifactId") is not None:
        out["artifact_id"] = data["artifactId"]
    else:
        out["artifact_id"] = ""
    if data.get("artifactType") is not None:
        import capo_continuum.types.issue_artifact_type

        out["artifact_type"] = (
            capo_continuum.types.issue_artifact_type._deserialize_json(
                data["artifactType"]
            )
        )
    else:
        import typing

        out["artifact_type"] = typing.cast(
            "capo_continuum.types.issue_artifact_type.IssueArtifactType", ""
        )
    if data.get("mediaType") is not None:
        out["media_type"] = data["mediaType"]
    else:
        out["media_type"] = ""
    if data.get("producer") is not None:
        import capo_continuum.types.issue_artifact_producer_summary

        out["producer"] = (
            capo_continuum.types.issue_artifact_producer_summary._deserialize_json(
                data["producer"]
            )
        )
    else:
        raise DeserializationError("IssueArtifactItem.producer required")
    if data.get("contentSizeBytes") is not None:
        out["content_size_bytes"] = data["contentSizeBytes"]
    else:
        out["content_size_bytes"] = 0
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
