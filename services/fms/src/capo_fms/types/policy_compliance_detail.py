"""Generated from Smithy shape ``com.amazonaws.fms#PolicyComplianceDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fms.types.aws_account_id
    import capo_fms.types.boolean
    import capo_fms.types.compliance_violators
    import capo_fms.types.issue_info_map
    import capo_fms.types.policy_id
    import capo_fms.types.time_stamp


class PolicyComplianceDetail(TypedDict, closed=True):
    policy_owner: NotRequired["capo_fms.types.aws_account_id.AWSAccountId"]
    """<p>The Amazon Web Services account that created the Firewall Manager policy.</p>"""
    policy_id: NotRequired["capo_fms.types.policy_id.PolicyId"]
    """<p>The ID of the Firewall Manager policy.</p>"""
    member_account: NotRequired["capo_fms.types.aws_account_id.AWSAccountId"]
    """<p>The Amazon Web Services account ID.</p>"""
    violators: NotRequired["capo_fms.types.compliance_violators.ComplianceViolators"]
    """<p>An array of resources that aren't protected by the WAF or Shield Advanced policy or that aren't in compliance with the security group policy.</p>"""
    evaluation_limit_exceeded: "capo_fms.types.boolean.Boolean"
    """<p>Indicates if over 100 resources are noncompliant with the Firewall Manager policy.</p>"""
    expired_at: NotRequired["capo_fms.types.time_stamp.TimeStamp"]
    """<p>A timestamp that indicates when the returned information should be considered out of date.</p>"""
    issue_info_map: NotRequired["capo_fms.types.issue_info_map.IssueInfoMap"]
    """<p>Details about problems with dependent services, such as WAF or Config, and the error message received that indicates the problem with the service.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PolicyComplianceDetail:
    out: PolicyComplianceDetail = {}  # type: ignore[typeddict-item]
    if data.get("PolicyOwner") is not None:
        out["policy_owner"] = data["PolicyOwner"]
    if data.get("PolicyId") is not None:
        out["policy_id"] = data["PolicyId"]
    if data.get("MemberAccount") is not None:
        out["member_account"] = data["MemberAccount"]
    if data.get("Violators") is not None:
        import capo_fms.types.compliance_violators

        out["violators"] = (
            capo_fms.types.compliance_violators._deserialize_aws_json_1_1(
                data["Violators"]
            )
        )
    if data.get("EvaluationLimitExceeded") is not None:
        out["evaluation_limit_exceeded"] = data["EvaluationLimitExceeded"]
    else:
        out["evaluation_limit_exceeded"] = False
    if data.get("ExpiredAt") is not None:
        import capo_fms.types.time_stamp

        out["expired_at"] = capo_fms.types.time_stamp._deserialize_aws_json_1_1(
            data["ExpiredAt"]
        )
    if data.get("IssueInfoMap") is not None:
        import capo_fms.types.issue_info_map

        out["issue_info_map"] = capo_fms.types.issue_info_map._deserialize_aws_json_1_1(
            data["IssueInfoMap"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> PolicyComplianceDetail:
    out: PolicyComplianceDetail = {}  # type: ignore[typeddict-item]
    if data.get("PolicyOwner") is not None:
        out["policy_owner"] = data["PolicyOwner"]
    if data.get("PolicyId") is not None:
        out["policy_id"] = data["PolicyId"]
    if data.get("MemberAccount") is not None:
        out["member_account"] = data["MemberAccount"]
    if data.get("Violators") is not None:
        import capo_fms.types.compliance_violators

        out["violators"] = capo_fms.types.compliance_violators._deserialize_cbor(
            data["Violators"]
        )
    if data.get("EvaluationLimitExceeded") is not None:
        out["evaluation_limit_exceeded"] = data["EvaluationLimitExceeded"]
    else:
        out["evaluation_limit_exceeded"] = False
    if data.get("ExpiredAt") is not None:
        import capo_fms.types.time_stamp

        out["expired_at"] = capo_fms.types.time_stamp._deserialize_cbor(
            data["ExpiredAt"]
        )
    if data.get("IssueInfoMap") is not None:
        import capo_fms.types.issue_info_map

        out["issue_info_map"] = capo_fms.types.issue_info_map._deserialize_cbor(
            data["IssueInfoMap"]
        )
    return out
