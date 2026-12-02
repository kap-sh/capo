"""Generated from Smithy shape ``com.amazonaws.sts#GetScopedCredentialsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_sts._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sts.types.credentials
    import capo_sts.types.scoped_policies_count_type
    import capo_sts.types.scoped_session
    import capo_sts.types.session_token_size_type
    import capo_sts.types.session_token_utilization_type
    import capo_sts.types.source_identity_type


class GetScopedCredentialsResponse(TypedDict, closed=True):
    credentials: NotRequired["capo_sts.types.credentials.Credentials"]
    """<p>The temporary security credentials for the scoped down session, which include an access key ID, a secret access key, and a security token.</p> <note> <p>The size of the security token that STS API operations return is not fixed. We strongly recommend that you make no assumptions about the maximum size.</p> </note>"""
    session_info: NotRequired["capo_sts.types.scoped_session.ScopedSession"]
    """<p>Metadata about the resulting scoped session, including its identifier and ARN. Because the identity does not change, the identifiers reflect the same principal and session name as the calling session.</p>"""
    session_token_utilization: NotRequired[
        "capo_sts.types.session_token_utilization_type.sessionTokenUtilizationType"
    ]
    session_token_size: NotRequired[
        "capo_sts.types.session_token_size_type.sessionTokenSizeType"
    ]
    scoped_policies_count: NotRequired[
        "capo_sts.types.scoped_policies_count_type.scopedPoliciesCountType"
    ]
    """<p> <code>GetScopedCredentials</code> can be called recursively and <code>ScopedPoliciesCount</code> specifies the number of scope down policies applied to the session. Each recursive call adds another scope down policy layer. A maximum of 3 scope down policy layers are allowed per session. If a session already has 3 <code>GetScopedCredentials</code> scope-down policies, a subsequent <code>GetScopedCredentials</code> call that supplies a <code>Policy</code> (attempting to append a fourth scope-down policy) is denied.</p>"""
    source_identity: NotRequired[
        "capo_sts.types.source_identity_type.sourceIdentityType"
    ]
    """<p>The source identity of the calling session, carried forward unchanged. This operation never sets or modifies the source identity; it reflects the value established when the source identity was first set. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_monitor.html">Monitor and control actions taken with assumed roles</a> in the IAM User Guide.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: GetScopedCredentialsResponse, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "credentials" in value:
        import capo_sts.types.credentials

        capo_sts.types.credentials.serialize_query(
            value["credentials"], pairs, f"{key_prefix}Credentials"
        )
    if "session_info" in value:
        import capo_sts.types.scoped_session

        capo_sts.types.scoped_session.serialize_query(
            value["session_info"], pairs, f"{key_prefix}SessionInfo"
        )
    if "session_token_utilization" in value:
        pairs.append(
            (
                f"{key_prefix}SessionTokenUtilization",
                str(value["session_token_utilization"]),
            )
        )
    if "session_token_size" in value:
        pairs.append(
            (f"{key_prefix}SessionTokenSize", str(value["session_token_size"]))
        )
    if "scoped_policies_count" in value:
        pairs.append(
            (f"{key_prefix}ScopedPoliciesCount", str(value["scoped_policies_count"]))
        )
    if "source_identity" in value:
        pairs.append((f"{key_prefix}SourceIdentity", str(value["source_identity"])))


def deserialize_query(el: Element) -> GetScopedCredentialsResponse:
    out: GetScopedCredentialsResponse = {}  # type: ignore[typeddict-item]
    child_credentials = el.find("Credentials")
    if child_credentials is not None:
        import capo_sts.types.credentials

        out["credentials"] = capo_sts.types.credentials.deserialize_query(
            child_credentials
        )
    child_session_info = el.find("SessionInfo")
    if child_session_info is not None:
        import capo_sts.types.scoped_session

        out["session_info"] = capo_sts.types.scoped_session.deserialize_query(
            child_session_info
        )
    child_session_token_utilization = el.find("SessionTokenUtilization")
    if child_session_token_utilization is not None:
        out["session_token_utilization"] = int(
            child_session_token_utilization.text or ""
        )
    child_session_token_size = el.find("SessionTokenSize")
    if child_session_token_size is not None:
        out["session_token_size"] = int(child_session_token_size.text or "")
    child_scoped_policies_count = el.find("ScopedPoliciesCount")
    if child_scoped_policies_count is not None:
        out["scoped_policies_count"] = int(child_scoped_policies_count.text or "")
    child_source_identity = el.find("SourceIdentity")
    if child_source_identity is not None:
        out["source_identity"] = str(child_source_identity.text or "")
    return out


def redact_sensitive(value: GetScopedCredentialsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "credentials" in value:
        import capo_sts.types.credentials

        out["credentials"] = capo_sts.types.credentials.redact_sensitive(
            value["credentials"]
        )
    return out
