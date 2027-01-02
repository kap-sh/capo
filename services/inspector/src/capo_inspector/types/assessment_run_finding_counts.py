"""Generated from Smithy shape ``com.amazonaws.inspector#AssessmentRunFindingCounts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.finding_count
    import capo_inspector.types.severity

AssessmentRunFindingCounts: TypeAlias = dict[
    "capo_inspector.types.severity.Severity",
    "capo_inspector.types.finding_count.FindingCount",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AssessmentRunFindingCounts:
    out: AssessmentRunFindingCounts = {}
    for key, value in data.items():
        import capo_inspector.types.severity

        if value is None:
            continue
        out[capo_inspector.types.severity._deserialize_aws_json_1_1(key)] = value
    return out
