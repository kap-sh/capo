"""Generated from Smithy shape ``com.amazonaws.codaaccess#GrantContext``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_coda_access.errors import DeserializationError

if TYPE_CHECKING:
    import capo_coda_access.types.issue_grant_context_request_id
    import capo_coda_access.types.provided_context
    import capo_coda_access.types.role_arn
    import capo_coda_access.types.timestamp


class GrantContext(TypedDict, closed=True):
    role_arn: "capo_coda_access.types.role_arn.RoleArn"
    """<p>The ARN of the role to assume. The grant context is valid only for this role.</p>"""
    provided_context: "capo_coda_access.types.provided_context.ProvidedContext"
    """<p>The entry to pass in <code>ProvidedContexts</code> on AssumeRole.</p>"""
    expires_at: "capo_coda_access.types.timestamp.Timestamp"
    """<p>The date and time when the grant context expires. Present the grant context to AssumeRole before this time.</p>"""
    request_id: "capo_coda_access.types.issue_grant_context_request_id.IssueGrantContextRequestId"
    """<p>The request ID of the IssueGrantContext call, which is also the <code>x-amzn-RequestId</code> response header and the <code>requestID</code> of the call's CloudTrail event. Use this value to correlate the AssumeRole call with that event.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GrantContext) -> dict:
    out: dict = {}
    out["RoleArn"] = value["role_arn"]
    import capo_coda_access.types.provided_context

    out["ProvidedContext"] = (
        capo_coda_access.types.provided_context.serialize_aws_json_1_0(
            value["provided_context"]
        )
    )
    import capo_coda_access.types.timestamp

    out["ExpiresAt"] = capo_coda_access.types.timestamp.serialize_aws_json_1_0(
        value["expires_at"]
    )
    out["RequestId"] = value["request_id"]
    return out


def deserialize_aws_json_1_0(data: dict) -> GrantContext:
    out: GrantContext = {}  # type: ignore[typeddict-item]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    else:
        out["role_arn"] = ""
    if data.get("ProvidedContext") is not None:
        import capo_coda_access.types.provided_context

        out["provided_context"] = (
            capo_coda_access.types.provided_context.deserialize_aws_json_1_0(
                data["ProvidedContext"]
            )
        )
    else:
        raise DeserializationError("GrantContext.provided_context required")
    if data.get("ExpiresAt") is not None:
        import capo_coda_access.types.timestamp

        out["expires_at"] = capo_coda_access.types.timestamp.deserialize_aws_json_1_0(
            data["ExpiresAt"]
        )
    else:
        import datetime

        out["expires_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    else:
        out["request_id"] = ""
    return out


def redact_sensitive(value: GrantContext) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "provided_context" in value:
        import capo_coda_access.types.provided_context

        out["provided_context"] = (
            capo_coda_access.types.provided_context.redact_sensitive(
                value["provided_context"]
            )
        )
    return out
