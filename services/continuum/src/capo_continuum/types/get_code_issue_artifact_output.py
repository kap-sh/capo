"""Generated from Smithy shape ``com.amazonaws.continuum#GetCodeIssueArtifactOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_continuum.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.issue_artifact_body
    import capo_continuum.types.issue_artifact_id
    import capo_continuum.types.issue_artifact_media_type
    import capo_continuum.types.issue_artifact_producer_summary
    import capo_continuum.types.issue_artifact_type


class GetCodeIssueArtifactOutput(TypedDict, closed=True):
    artifact_id: "capo_continuum.types.issue_artifact_id.IssueArtifactId"
    """<p>The identifier of the artifact.</p>"""
    artifact_type: "capo_continuum.types.issue_artifact_type.IssueArtifactType"
    """<p>The artifact Type.</p>"""
    media_type: "capo_continuum.types.issue_artifact_media_type.IssueArtifactMediaType"
    """<p>The media Type.</p>"""
    body: "capo_continuum.types.issue_artifact_body.IssueArtifactBody"
    """<p>The projected body of an artifact. The active member is selected by the artifact's artifactType, and for a type that carries more than one payload kind by the stored content's own discriminator; <code>raw</code> carries content for types with no defined shape yet and for content that did not match its shape.</p>"""
    metadata: NotRequired["object"]
    """<p>The metadata.</p>"""
    producer: "capo_continuum.types.issue_artifact_producer_summary.IssueArtifactProducerSummary"
    """<p>The producer.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the resource was created.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetCodeIssueArtifactOutput) -> dict:
    out: dict = {}
    out["artifactId"] = value["artifact_id"]
    import capo_continuum.types.issue_artifact_type

    out["artifactType"] = capo_continuum.types.issue_artifact_type.serialize_json(
        value["artifact_type"]
    )
    out["mediaType"] = value["media_type"]
    import capo_continuum.types.issue_artifact_body

    out["body"] = capo_continuum.types.issue_artifact_body.serialize_json(value["body"])
    if "metadata" in value:
        out["metadata"] = value["metadata"]
    import capo_continuum.types.issue_artifact_producer_summary

    out["producer"] = (
        capo_continuum.types.issue_artifact_producer_summary.serialize_json(
            value["producer"]
        )
    )
    import capo_continuum._protocol.serialize

    out["createdAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["created_at"]
    )
    return out


def deserialize_json(data: dict) -> GetCodeIssueArtifactOutput:
    out: GetCodeIssueArtifactOutput = {}  # type: ignore[typeddict-item]
    if data.get("artifactId") is not None:
        out["artifact_id"] = data["artifactId"]
    else:
        out["artifact_id"] = ""
    if data.get("artifactType") is not None:
        import capo_continuum.types.issue_artifact_type

        out["artifact_type"] = (
            capo_continuum.types.issue_artifact_type.deserialize_json(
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
    if data.get("body") is not None:
        import capo_continuum.types.issue_artifact_body

        out["body"] = capo_continuum.types.issue_artifact_body.deserialize_json(
            data["body"]
        )
    else:
        out["body"] = {"$unknown": {"name": ""}}
    if data.get("metadata") is not None:
        out["metadata"] = data["metadata"]
    if data.get("producer") is not None:
        import capo_continuum.types.issue_artifact_producer_summary

        out["producer"] = (
            capo_continuum.types.issue_artifact_producer_summary.deserialize_json(
                data["producer"]
            )
        )
    else:
        raise DeserializationError("GetCodeIssueArtifactOutput.producer required")
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
