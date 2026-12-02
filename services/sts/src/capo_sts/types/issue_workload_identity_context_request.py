"""Generated from Smithy shape ``com.amazonaws.sts#IssueWorkloadIdentityContextRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_sts._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sts.types.arn_type
    import capo_sts.types.attestation_document_type
    import capo_sts.types.workload_identity_context_duration_seconds_type
    import capo_sts.types.workload_identity_session_duration_seconds_type
    import capo_sts.types.workload_identity_template_arn_type


class IssueWorkloadIdentityContextRequest(TypedDict, closed=True):
    workload_identity_template_arn: NotRequired[
        "capo_sts.types.workload_identity_template_arn_type.workloadIdentityTemplateArnType"
    ]
    """<p>The Amazon Resource Name (ARN) of the workload identity template that Amazon Web Services STS uses to build the identity of the workload from the attested values. The ARN of a template that an organization owns contains the organization ID in place of the account ID.</p> <p>If you don't specify a template, the request fails with a validation error.</p>"""
    attestation_document: (
        "capo_sts.types.attestation_document_type.attestationDocumentType"
    )
    """<p>The facts that the calling service attests about the workload, as a JSON object. The keys and value types that the document can contain are set for each calling service. The document must be a single JSON object of up to 2,048 characters, with at least one key. Each value is a non-empty string of printable characters.</p> <p>Amazon Web Services STS records the attestation document in the CloudTrail event for the request, so don't put secrets in it. If the document isn't valid, the request fails with <code>InvalidAttestationDocumentException</code>.</p>"""
    target_role_arn: NotRequired["capo_sts.types.arn_type.arnType"]
    """<p>The Amazon Resource Name (ARN) of the role that the calling service assumes with the context. The role must be in the account that owns the template. For a template that an organization owns, the role must be in the source account. If the role doesn't exist or is in another account, the request fails with <code>AccessDenied</code>.</p> <p>If you don't specify a role, the response contains only the <code>Subject</code> and the <code>ProviderArn</code>, with no context assertion to pass to <code>AssumeRole</code>.</p>"""
    duration_seconds: NotRequired[
        "capo_sts.types.workload_identity_context_duration_seconds_type.workloadIdentityContextDurationSecondsType"
    ]
    """<p>The time, in seconds, during which the calling service can pass the context to <code>AssumeRole</code>. The value can range from 60 seconds (1 minute) to 300 seconds (5 minutes). If you don't specify a value, the value is 60 seconds.</p>"""
    session_duration_seconds: NotRequired[
        "capo_sts.types.workload_identity_session_duration_seconds_type.workloadIdentitySessionDurationSecondsType"
    ]
    """<p>The longest time, in seconds, that a role session from this context can last, counted from when Amazon Web Services STS issues the context. The value can range from 900 seconds (15 minutes) to 43,200 seconds (12 hours). The role session that <code>AssumeRole</code> returns ends at the earlier of this time and the session duration that the <code>AssumeRole</code> request sets.</p> <p>If you don't specify a value, the context doesn't limit the session duration.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: IssueWorkloadIdentityContextRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "workload_identity_template_arn" in value:
        pairs.append(
            (
                f"{key_prefix}WorkloadIdentityTemplateArn",
                str(value["workload_identity_template_arn"]),
            )
        )
    pairs.append(
        (f"{key_prefix}AttestationDocument", str(value["attestation_document"]))
    )
    if "target_role_arn" in value:
        pairs.append((f"{key_prefix}TargetRoleArn", str(value["target_role_arn"])))
    if "duration_seconds" in value:
        pairs.append((f"{key_prefix}DurationSeconds", str(value["duration_seconds"])))
    if "session_duration_seconds" in value:
        pairs.append(
            (
                f"{key_prefix}SessionDurationSeconds",
                str(value["session_duration_seconds"]),
            )
        )


def deserialize_query(el: Element) -> IssueWorkloadIdentityContextRequest:
    out: IssueWorkloadIdentityContextRequest = {}  # type: ignore[typeddict-item]
    child_workload_identity_template_arn = el.find("WorkloadIdentityTemplateArn")
    if child_workload_identity_template_arn is not None:
        out["workload_identity_template_arn"] = str(
            child_workload_identity_template_arn.text or ""
        )
    child_attestation_document = el.find("AttestationDocument")
    if child_attestation_document is not None:
        out["attestation_document"] = str(child_attestation_document.text or "")
    else:
        out["attestation_document"] = ""
    child_target_role_arn = el.find("TargetRoleArn")
    if child_target_role_arn is not None:
        out["target_role_arn"] = str(child_target_role_arn.text or "")
    child_duration_seconds = el.find("DurationSeconds")
    if child_duration_seconds is not None:
        out["duration_seconds"] = int(child_duration_seconds.text or "")
    child_session_duration_seconds = el.find("SessionDurationSeconds")
    if child_session_duration_seconds is not None:
        out["session_duration_seconds"] = int(child_session_duration_seconds.text or "")
    return out
