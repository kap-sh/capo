"""Generated from Smithy shape ``com.amazonaws.sts#GetScopedCredentialsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_sts._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sts.types.minimum_session_token_size_type
    import capo_sts.types.scoped_credential_duration_seconds_type
    import capo_sts.types.scoped_session_description_type
    import capo_sts.types.session_policy_document_type


class GetScopedCredentialsRequest(TypedDict, closed=True):
    policy: NotRequired[
        "capo_sts.types.session_policy_document_type.sessionPolicyDocumentType"
    ]
    r"""<p>An IAM policy in JSON format that you want to use as a scope down policy.</p> <p>A request must provide at least one of <code>Policy</code> or <code>DurationSeconds</code>. Both parameters are optional individually, but you must specify at least one of them.</p> <p>The resulting session's permissions are the intersection of the calling session's existing permissions and this scope down policy. You cannot use this scope down policy to grant more permissions than the calling session already has.</p> <p>The plaintext of the scope down policy cannot exceed 2,048 characters. The JSON policy characters can be any ASCII character from the space character to the end of the valid character list (\u0020 through \u00FF). It can also include the tab (\u0009), linefeed (\u000A), and carriage return (\u000D) characters.</p> <note> <p>If the session token exceeds the maximum allowed size, <code>GetScopedCredentials</code> returns a <code>PackedPolicyTooLarge</code> error. Reduce the size of the scope down policy and try again.</p> <p>If the document is not valid IAM policy JSON, <code>GetScopedCredentials</code> returns a <code>MalformedPolicyDocument</code> error. Correct the policy document and try again.</p> </note>"""
    duration_seconds: NotRequired[
        "capo_sts.types.scoped_credential_duration_seconds_type.scopedCredentialDurationSecondsType"
    ]
    """<p>The duration, in seconds, of the resulting scoped down credentials. The value can range from 1 second to 129,600 seconds (36 hours).</p> <p>If you do not specify this value, the scoped down credentials will inherit the calling session's expiration time.</p>"""
    minimum_session_token_size: NotRequired[
        "capo_sts.types.minimum_session_token_size_type.minimumSessionTokenSizeType"
    ]
    scoped_session_description: NotRequired[
        "capo_sts.types.scoped_session_description_type.scopedSessionDescriptionType"
    ]
    """<p>A caller-supplied description of the scoped session. The value cannot exceed 256 characters. This description is logged to CloudTrail for the request, so you can use it to record the purpose of the scoped session.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: GetScopedCredentialsRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "policy" in value:
        pairs.append((f"{key_prefix}Policy", str(value["policy"])))
    if "duration_seconds" in value:
        pairs.append((f"{key_prefix}DurationSeconds", str(value["duration_seconds"])))
    if "minimum_session_token_size" in value:
        pairs.append(
            (
                f"{key_prefix}MinimumSessionTokenSize",
                str(value["minimum_session_token_size"]),
            )
        )
    if "scoped_session_description" in value:
        pairs.append(
            (
                f"{key_prefix}ScopedSessionDescription",
                str(value["scoped_session_description"]),
            )
        )


def deserialize_query(el: Element) -> GetScopedCredentialsRequest:
    out: GetScopedCredentialsRequest = {}  # type: ignore[typeddict-item]
    child_policy = el.find("Policy")
    if child_policy is not None:
        out["policy"] = str(child_policy.text or "")
    child_duration_seconds = el.find("DurationSeconds")
    if child_duration_seconds is not None:
        out["duration_seconds"] = int(child_duration_seconds.text or "")
    child_minimum_session_token_size = el.find("MinimumSessionTokenSize")
    if child_minimum_session_token_size is not None:
        out["minimum_session_token_size"] = int(
            child_minimum_session_token_size.text or ""
        )
    child_scoped_session_description = el.find("ScopedSessionDescription")
    if child_scoped_session_description is not None:
        out["scoped_session_description"] = str(
            child_scoped_session_description.text or ""
        )
    return out
