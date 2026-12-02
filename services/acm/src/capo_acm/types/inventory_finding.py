"""Generated from Smithy shape ``com.amazonaws.acm#InventoryFinding``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_acm.types.content_hash_identifier
    import capo_acm.types.finding_id
    import capo_acm.types.finding_reason
    import capo_acm.types.finding_rule_id
    import capo_acm.types.finding_scope
    import capo_acm.types.finding_severity


class InventoryFinding(TypedDict, closed=True):
    finding_id: "capo_acm.types.finding_id.FindingId"
    """Identifies the finding. It stays the same for the same rule and the same evaluated subject, across evaluations and pages. Use it to recognize a finding that is returned again. It is opaque: do not parse it or build one."""
    certificate_identifier: (
        "capo_acm.types.content_hash_identifier.ContentHashIdentifier"
    )
    """The identifier of the certificate whose findings were requested."""
    rule_id: "capo_acm.types.finding_rule_id.FindingRuleId"
    """The rule that produced the finding."""
    severity: "capo_acm.types.finding_severity.FindingSeverity"
    """How severe the finding is."""
    scope: "capo_acm.types.finding_scope.FindingScope"
    """What the rule evaluated."""
    reason: NotRequired["capo_acm.types.finding_reason.FindingReason"]
    """Why the rule fired, for a rule with more than one cause. FindingReason lists which rules return which reasons. Absent for a rule with one cause."""
    expected: NotRequired["str"]
    """What the rule requires, up to 1,024 characters. Absent when the rule does not describe it."""
    actual: NotRequired["str"]
    """What the rule found, up to 1,024 characters. Absent when the rule does not describe it."""
    remediation: NotRequired["str"]
    """How to resolve the finding, up to 1,024 characters. Absent when the rule does not describe it."""
    evaluated_at: "datetime.datetime"
    """When the finding was opened or its content last changed, to the second. A change in severity counts as a change in content. Evaluating an unchanged finding again does not change this time."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryFinding) -> dict:
    out: dict = {}
    out["FindingId"] = value["finding_id"]
    out["CertificateIdentifier"] = value["certificate_identifier"]
    import capo_acm.types.finding_rule_id

    out["RuleId"] = capo_acm.types.finding_rule_id.serialize_aws_json_1_1(
        value["rule_id"]
    )
    import capo_acm.types.finding_severity

    out["Severity"] = capo_acm.types.finding_severity.serialize_aws_json_1_1(
        value["severity"]
    )
    import capo_acm.types.finding_scope

    out["Scope"] = capo_acm.types.finding_scope.serialize_aws_json_1_1(value["scope"])
    if "reason" in value:
        import capo_acm.types.finding_reason

        out["Reason"] = capo_acm.types.finding_reason.serialize_aws_json_1_1(
            value["reason"]
        )
    if "expected" in value:
        out["Expected"] = value["expected"]
    if "actual" in value:
        out["Actual"] = value["actual"]
    if "remediation" in value:
        out["Remediation"] = value["remediation"]
    import capo_acm.types._prelude.timestamp

    out["EvaluatedAt"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
        value["evaluated_at"]
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> InventoryFinding:
    out: InventoryFinding = {}  # type: ignore[typeddict-item]
    if data.get("FindingId") is not None:
        out["finding_id"] = data["FindingId"]
    else:
        out["finding_id"] = ""
    if data.get("CertificateIdentifier") is not None:
        out["certificate_identifier"] = data["CertificateIdentifier"]
    else:
        out["certificate_identifier"] = ""
    if data.get("RuleId") is not None:
        import capo_acm.types.finding_rule_id

        out["rule_id"] = capo_acm.types.finding_rule_id.deserialize_aws_json_1_1(
            data["RuleId"]
        )
    else:
        import typing

        out["rule_id"] = typing.cast("capo_acm.types.finding_rule_id.FindingRuleId", "")
    if data.get("Severity") is not None:
        import capo_acm.types.finding_severity

        out["severity"] = capo_acm.types.finding_severity.deserialize_aws_json_1_1(
            data["Severity"]
        )
    else:
        import typing

        out["severity"] = typing.cast(
            "capo_acm.types.finding_severity.FindingSeverity", ""
        )
    if data.get("Scope") is not None:
        import capo_acm.types.finding_scope

        out["scope"] = capo_acm.types.finding_scope.deserialize_aws_json_1_1(
            data["Scope"]
        )
    else:
        out["scope"] = {"$unknown": {"name": ""}}
    if data.get("Reason") is not None:
        import capo_acm.types.finding_reason

        out["reason"] = capo_acm.types.finding_reason.deserialize_aws_json_1_1(
            data["Reason"]
        )
    if data.get("Expected") is not None:
        out["expected"] = data["Expected"]
    if data.get("Actual") is not None:
        out["actual"] = data["Actual"]
    if data.get("Remediation") is not None:
        out["remediation"] = data["Remediation"]
    if data.get("EvaluatedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["evaluated_at"] = (
            capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
                data["EvaluatedAt"]
            )
        )
    else:
        import datetime

        out["evaluated_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
