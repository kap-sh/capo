"""Generated from Smithy shape ``com.amazonaws.codepipeline#CurrentRevision``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.revision
    import capo_codepipeline.types.revision_change_identifier
    import capo_codepipeline.types.revision_summary
    import capo_codepipeline.types.time


class CurrentRevision(TypedDict, closed=True):
    revision: "capo_codepipeline.types.revision.Revision"
    """<p>The revision ID of the current version of an artifact.</p>"""
    change_identifier: (
        "capo_codepipeline.types.revision_change_identifier.RevisionChangeIdentifier"
    )
    """<p>The change identifier for the current revision.</p>"""
    created: NotRequired["capo_codepipeline.types.time.Time"]
    """<p>The date and time when the most recent revision of the artifact was created, in timestamp format.</p>"""
    revision_summary: NotRequired[
        "capo_codepipeline.types.revision_summary.RevisionSummary"
    ]
    """<p>The summary of the most recent revision of the artifact.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CurrentRevision) -> dict:
    out: dict = {}
    out["revision"] = value["revision"]
    out["changeIdentifier"] = value["change_identifier"]
    if "created" in value:
        import capo_codepipeline.types.time

        out["created"] = capo_codepipeline.types.time._serialize_aws_json_1_1(
            value["created"]
        )
    if "revision_summary" in value:
        out["revisionSummary"] = value["revision_summary"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CurrentRevision) -> dict:
    out: dict = {}
    out["revision"] = value["revision"]
    out["changeIdentifier"] = value["change_identifier"]
    if "created" in value:
        import capo_codepipeline.types.time

        out["created"] = capo_codepipeline.types.time._serialize_cbor(value["created"])
    if "revision_summary" in value:
        out["revisionSummary"] = value["revision_summary"]
    return out
