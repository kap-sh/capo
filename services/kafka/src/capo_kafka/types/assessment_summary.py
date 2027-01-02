"""Generated from Smithy shape ``com.amazonaws.kafka#AssessmentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__boolean
    import capo_kafka.types.__integer
    import capo_kafka.types.__map_of__integer


class AssessmentSummary(TypedDict, closed=True):
    by_category: NotRequired["capo_kafka.types.__map_of__integer.__mapOf__integer"]
    """<p>Count of findings grouped by category.</p>"""
    by_severity: NotRequired["capo_kafka.types.__map_of__integer.__mapOf__integer"]
    """<p>Count of findings grouped by severity.</p>"""
    findings_capped: NotRequired["capo_kafka.types.__boolean.__boolean"]
    """<p>True when the assessment detected more findings than it stores. Resolve the reported findings and re-run the assessment to surface the remaining ones.</p>"""
    has_blocking_findings: NotRequired["capo_kafka.types.__boolean.__boolean"]
    """<p>True when the assessment detected at least one ERROR-severity finding. ERROR findings block the migration until resolved.</p>"""
    total_findings: NotRequired["capo_kafka.types.__integer.__integer"]
    """<p>The total number of findings detected by the assessment, including any findings beyond the stored-findings cap.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssessmentSummary:
    out: AssessmentSummary = {}  # type: ignore[typeddict-item]
    if data.get("byCategory") is not None:
        import capo_kafka.types.__map_of__integer

        out["by_category"] = capo_kafka.types.__map_of__integer._deserialize_json(
            data["byCategory"]
        )
    if data.get("bySeverity") is not None:
        import capo_kafka.types.__map_of__integer

        out["by_severity"] = capo_kafka.types.__map_of__integer._deserialize_json(
            data["bySeverity"]
        )
    if data.get("findingsCapped") is not None:
        out["findings_capped"] = data["findingsCapped"]
    if data.get("hasBlockingFindings") is not None:
        out["has_blocking_findings"] = data["hasBlockingFindings"]
    if data.get("totalFindings") is not None:
        out["total_findings"] = data["totalFindings"]
    return out
