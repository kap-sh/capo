"""Generated from Smithy shape ``com.amazonaws.kafka#AssessmentFinding``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.finding_category
    import capo_kafka.types.finding_remediation
    import capo_kafka.types.finding_severity


class AssessmentFinding(TypedDict, closed=True):
    category: NotRequired["capo_kafka.types.finding_category.FindingCategory"]
    """<p>The category of this finding.</p>"""
    finding_id: NotRequired["capo_kafka.types.__string.__string"]
    """<p>A deterministic content-based identifier for this finding. Generated from hash(category + resource + check_type). The same resource with the same problem always produces the same findingId across assessment runs.</p>"""
    message: NotRequired["capo_kafka.types.__string.__string"]
    """<p>Human-readable description of what is wrong, why it matters, and what to do.</p>"""
    remediation: NotRequired["capo_kafka.types.finding_remediation.FindingRemediation"]
    """<p>Guidance for resolving this finding. Absent when no specific remediation applies.</p>"""
    resource: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The specific resource affected (e.g., topic name). Absent for cluster-level findings.</p>"""
    severity: NotRequired["capo_kafka.types.finding_severity.FindingSeverity"]
    """<p>The severity of this finding.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AssessmentFinding) -> dict:
    out: dict = {}
    if "category" in value:
        import capo_kafka.types.finding_category

        out["category"] = capo_kafka.types.finding_category.serialize_json(
            value["category"]
        )
    if "finding_id" in value:
        out["findingId"] = value["finding_id"]
    if "message" in value:
        out["message"] = value["message"]
    if "remediation" in value:
        import capo_kafka.types.finding_remediation

        out["remediation"] = capo_kafka.types.finding_remediation.serialize_json(
            value["remediation"]
        )
    if "resource" in value:
        out["resource"] = value["resource"]
    if "severity" in value:
        import capo_kafka.types.finding_severity

        out["severity"] = capo_kafka.types.finding_severity.serialize_json(
            value["severity"]
        )
    return out


def deserialize_json(data: dict) -> AssessmentFinding:
    out: AssessmentFinding = {}  # type: ignore[typeddict-item]
    if data.get("category") is not None:
        import capo_kafka.types.finding_category

        out["category"] = capo_kafka.types.finding_category.deserialize_json(
            data["category"]
        )
    if data.get("findingId") is not None:
        out["finding_id"] = data["findingId"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("remediation") is not None:
        import capo_kafka.types.finding_remediation

        out["remediation"] = capo_kafka.types.finding_remediation.deserialize_json(
            data["remediation"]
        )
    if data.get("resource") is not None:
        out["resource"] = data["resource"]
    if data.get("severity") is not None:
        import capo_kafka.types.finding_severity

        out["severity"] = capo_kafka.types.finding_severity.deserialize_json(
            data["severity"]
        )
    return out
