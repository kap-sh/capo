"""Generated from Smithy shape ``com.amazonaws.inspector#InspectorServiceAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector.types.arn
    import capo_inspector.types.numeric_version


class InspectorServiceAttributes(TypedDict, closed=True):
    schema_version: "capo_inspector.types.numeric_version.NumericVersion"
    """<p>The schema version of this data type.</p>"""
    assessment_run_arn: NotRequired["capo_inspector.types.arn.Arn"]
    """<p>The ARN of the assessment run during which the finding is generated.</p>"""
    rules_package_arn: NotRequired["capo_inspector.types.arn.Arn"]
    """<p>The ARN of the rules package that is used to generate the finding.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InspectorServiceAttributes:
    out: InspectorServiceAttributes = {}  # type: ignore[typeddict-item]
    if data.get("schemaVersion") is not None:
        out["schema_version"] = data["schemaVersion"]
    else:
        out["schema_version"] = 0
    if data.get("assessmentRunArn") is not None:
        out["assessment_run_arn"] = data["assessmentRunArn"]
    if data.get("rulesPackageArn") is not None:
        out["rules_package_arn"] = data["rulesPackageArn"]
    return out
