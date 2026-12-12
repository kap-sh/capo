"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionIssue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_issue_code
    import capo_opensearch.types.string


class IngestionIssue(TypedDict, closed=True):
    code: NotRequired["capo_opensearch.types.ingestion_issue_code.IngestionIssueCode"]
    """<p>The code that identifies the issue.</p>"""
    message: NotRequired["capo_opensearch.types.string.String"]
    """<p>A description of the issue.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: IngestionIssue) -> dict:
    out: dict = {}
    if "code" in value:
        import capo_opensearch.types.ingestion_issue_code

        out["Code"] = capo_opensearch.types.ingestion_issue_code.serialize_json(
            value["code"]
        )
    if "message" in value:
        out["Message"] = value["message"]
    return out


def deserialize_json(data: dict) -> IngestionIssue:
    out: IngestionIssue = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_opensearch.types.ingestion_issue_code

        out["code"] = capo_opensearch.types.ingestion_issue_code.deserialize_json(
            data["Code"]
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
