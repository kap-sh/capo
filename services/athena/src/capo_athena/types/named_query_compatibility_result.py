"""Generated from Smithy shape ``com.amazonaws.athena#NamedQueryCompatibilityResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.compatibility_confidence
    import capo_athena.types.compatibility_id
    import capo_athena.types.compatibility_status
    import capo_athena.types.compatibility_summary_string
    import capo_athena.types.query_string


class NamedQueryCompatibilityResult(TypedDict, closed=True):
    id: NotRequired["capo_athena.types.compatibility_id.CompatibilityId"]
    """<p>The unique ID of the translation.</p>"""
    target_query: NotRequired["capo_athena.types.query_string.QueryString"]
    """<p>The translated query string for DuckDB.</p>"""
    status: NotRequired["capo_athena.types.compatibility_status.CompatibilityStatus"]
    """<p>The status of the translation. Valid values are <code>SUCCEEDED</code> and <code>FAILED</code>.</p>"""
    confidence: NotRequired[
        "capo_athena.types.compatibility_confidence.CompatibilityConfidence"
    ]
    """<p>The confidence that the translated query is equivalent to the original query. Valid values are <code>NO_TRANSLATION_NEEDED</code>, <code>TRANSLATED_TO_TARGET_DIALECT</code>, and <code>TRANSLATION_NEEDS_HUMAN_REVIEW</code>.</p>"""
    result_summary: NotRequired[
        "capo_athena.types.compatibility_summary_string.CompatibilitySummaryString"
    ]
    """<p>A JSON-formatted summary of the translation, including any validation checks that were run and their results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: NamedQueryCompatibilityResult) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "target_query" in value:
        out["TargetQuery"] = value["target_query"]
    if "status" in value:
        import capo_athena.types.compatibility_status

        out["Status"] = capo_athena.types.compatibility_status.serialize_json(
            value["status"]
        )
    if "confidence" in value:
        import capo_athena.types.compatibility_confidence

        out["Confidence"] = capo_athena.types.compatibility_confidence.serialize_json(
            value["confidence"]
        )
    if "result_summary" in value:
        out["ResultSummary"] = value["result_summary"]
    return out


def deserialize_json(data: dict) -> NamedQueryCompatibilityResult:
    out: NamedQueryCompatibilityResult = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("TargetQuery") is not None:
        out["target_query"] = data["TargetQuery"]
    if data.get("Status") is not None:
        import capo_athena.types.compatibility_status

        out["status"] = capo_athena.types.compatibility_status.deserialize_json(
            data["Status"]
        )
    if data.get("Confidence") is not None:
        import capo_athena.types.compatibility_confidence

        out["confidence"] = capo_athena.types.compatibility_confidence.deserialize_json(
            data["Confidence"]
        )
    if data.get("ResultSummary") is not None:
        out["result_summary"] = data["ResultSummary"]
    return out
