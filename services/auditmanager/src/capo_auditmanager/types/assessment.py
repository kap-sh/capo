"""Generated from Smithy shape ``com.amazonaws.auditmanager#Assessment``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.assessment_framework
    import capo_auditmanager.types.assessment_metadata
    import capo_auditmanager.types.audit_manager_arn
    import capo_auditmanager.types.aws_account
    import capo_auditmanager.types.tag_map


class Assessment(TypedDict, closed=True):
    arn: NotRequired["capo_auditmanager.types.audit_manager_arn.AuditManagerArn"]
    """<p> The Amazon Resource Name (ARN) of the assessment. </p>"""
    aws_account: NotRequired["capo_auditmanager.types.aws_account.AWSAccount"]
    """<p> The Amazon Web Services account that's associated with the assessment. </p>"""
    metadata: NotRequired[
        "capo_auditmanager.types.assessment_metadata.AssessmentMetadata"
    ]
    """<p> The metadata for the assessment. </p>"""
    framework: NotRequired[
        "capo_auditmanager.types.assessment_framework.AssessmentFramework"
    ]
    """<p> The framework that the assessment was created from. </p>"""
    tags: NotRequired["capo_auditmanager.types.tag_map.TagMap"]
    """<p> The tags that are associated with the assessment. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Assessment:
    out: Assessment = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("awsAccount") is not None:
        import capo_auditmanager.types.aws_account

        out["aws_account"] = capo_auditmanager.types.aws_account._deserialize_json(
            data["awsAccount"]
        )
    if data.get("metadata") is not None:
        import capo_auditmanager.types.assessment_metadata

        out["metadata"] = capo_auditmanager.types.assessment_metadata._deserialize_json(
            data["metadata"]
        )
    if data.get("framework") is not None:
        import capo_auditmanager.types.assessment_framework

        out["framework"] = (
            capo_auditmanager.types.assessment_framework._deserialize_json(
                data["framework"]
            )
        )
    if data.get("tags") is not None:
        import capo_auditmanager.types.tag_map

        out["tags"] = capo_auditmanager.types.tag_map._deserialize_json(data["tags"])
    return out


def _redact_sensitive(value: Assessment) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "aws_account" in value:
        import capo_auditmanager.types.aws_account

        out["aws_account"] = capo_auditmanager.types.aws_account._redact_sensitive(
            value["aws_account"]
        )
    if "metadata" in value:
        import capo_auditmanager.types.assessment_metadata

        out["metadata"] = capo_auditmanager.types.assessment_metadata._redact_sensitive(
            value["metadata"]
        )
    if "framework" in value:
        out["framework"] = "*** Sensitive Data Redacted ***"
    return out
