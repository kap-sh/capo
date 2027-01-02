"""Generated from Smithy shape ``com.amazonaws.sts#IssueWorkloadIdentityContextResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_sts._protocol.xml import Element
from capo_sts.errors import DeserializationError

if TYPE_CHECKING:
    import capo_sts.types.assertion_audience_type
    import capo_sts.types.date_type
    import capo_sts.types.provided_context
    import capo_sts.types.subject


class IssueWorkloadIdentityContextResponse(TypedDict, closed=True):
    provided_context: "capo_sts.types.provided_context.ProvidedContext"
    """<p>The context to pass to <a>AssumeRole</a> in <code>ProvidedContexts</code>. <code>ProviderArn</code> is the ARN of the workload identity provider that issued the context. <code>ContextAssertion</code> is the signed and encrypted context. It is present only if the request specified <code>TargetRoleArn</code>.</p> <p>Pass the context as the only entry in <code>ProvidedContexts</code>. Treat the context assertion like a credential until it expires.</p>"""
    subject: "capo_sts.types.subject.Subject"
    """<p>The identifier of the workload, up to 256 characters. For a workload identity provider that uses the SPIFFE naming scheme, this is the SPIFFE ID of the workload, for example <code>spiffe://example.org/payments/checkout</code>. A role session from this context carries this value as the identity of the workload.</p>"""
    audience: NotRequired[
        "capo_sts.types.assertion_audience_type.assertionAudienceType"
    ]
    """<p>The Amazon Web Services service principal that can pass the context to <code>AssumeRole</code>. This is the service principal of the caller. Present only if the request specified <code>TargetRoleArn</code>.</p>"""
    expiration: NotRequired["capo_sts.types.date_type.dateType"]
    """<p>The date and time, in UTC, after which <code>AssumeRole</code> no longer accepts the context. Present only if the request specified <code>TargetRoleArn</code>.</p>"""
    session_expiration: NotRequired["capo_sts.types.date_type.dateType"]
    """<p>The latest date and time, in UTC, at which a role session from this context can end. Present only if the request specified both <code>TargetRoleArn</code> and <code>SessionDurationSeconds</code>.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> IssueWorkloadIdentityContextResponse:
    out: IssueWorkloadIdentityContextResponse = {}  # type: ignore[typeddict-item]
    child_provided_context = el.find("ProvidedContext")
    if child_provided_context is not None:
        import capo_sts.types.provided_context

        out["provided_context"] = capo_sts.types.provided_context._deserialize_query(
            child_provided_context
        )
    else:
        raise DeserializationError(
            "IssueWorkloadIdentityContextResponse.provided_context required"
        )
    child_subject = el.find("Subject")
    if child_subject is not None:
        out["subject"] = str(child_subject.text or "")
    else:
        out["subject"] = ""
    child_audience = el.find("Audience")
    if child_audience is not None:
        out["audience"] = str(child_audience.text or "")
    child_expiration = el.find("Expiration")
    if child_expiration is not None:
        import capo_sts.types.date_type

        out["expiration"] = capo_sts.types.date_type._deserialize_query(
            child_expiration
        )
    child_session_expiration = el.find("SessionExpiration")
    if child_session_expiration is not None:
        import capo_sts.types.date_type

        out["session_expiration"] = capo_sts.types.date_type._deserialize_query(
            child_session_expiration
        )
    return out
