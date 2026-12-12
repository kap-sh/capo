"""Generated from Smithy shape ``com.amazonaws.sts#AssumeRoleWithWebIdentityRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_sts._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sts.types.arn_type
    import capo_sts.types.client_token_type
    import capo_sts.types.minimum_session_token_size_type
    import capo_sts.types.policy_descriptor_list_type
    import capo_sts.types.role_duration_seconds_type
    import capo_sts.types.role_session_name_type
    import capo_sts.types.session_policy_document_type
    import capo_sts.types.url_type


class AssumeRoleWithWebIdentityRequest(TypedDict, closed=True):
    role_arn: "capo_sts.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the role that the caller is assuming.</p> <p>Your identity provider can limit which roles you can assume, by including the <code>https://aws.amazon.com/roles</code> claim in the identity token. When the token carries that claim, the claim's list of role ARNs must include the value of this parameter. Otherwise, STS returns <code>InvalidIdentityToken</code>. When the token does not carry the claim, only the role's trust policy limits which roles you can assume.</p> <p>When the claim authorizes the role, STS sets the <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#condition-keys-sts"> <code>sts:RoleAuthorizedByIdp</code> </a> condition key to <code>true</code> for the request. A role trust policy or a resource control policy can require that value. Requiring it means you can assume the role only when your provider named the role in the token.</p> <note> <p>Additional considerations apply to Amazon Cognito identity pools that assume <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies-cross-account-resource-access.html">cross-account IAM roles</a>. The trust policies of these roles must accept the <code>cognito-identity.amazonaws.com</code> service principal and must contain the <code>cognito-identity.amazonaws.com:aud</code> condition key to restrict role assumption to users from your intended identity pools. A policy that trusts Amazon Cognito identity pools without this condition creates a risk that a user from an unintended identity pool can assume the role. For more information, see <a href="https://docs.aws.amazon.com/cognito/latest/developerguide/iam-roles.html#trust-policies"> Trust policies for IAM roles in Basic (Classic) authentication </a> in the <i>Amazon Cognito Developer Guide</i>.</p> </note>"""
    role_session_name: NotRequired[
        "capo_sts.types.role_session_name_type.roleSessionNameType"
    ]
    """<p>An identifier for the assumed role session. Typically, you pass the name or identifier that is associated with the user who is using your application. That way, the temporary security credentials that your application will use are associated with that user. This session name is included as part of the ARN and assumed role ID in the <code>AssumedRoleUser</code> response element.</p> <p>Your identity provider can name the session instead, by including the <code>https://aws.amazon.com/role_session_name</code> claim in the identity token. When the token carries that claim, its value names the session; otherwise the <code>RoleSessionName</code> parameter names it. You must supply one or the other, and if you supply both they must match exactly, including letter case. STS returns <code>ValidationError</code> when the request omits the <code>RoleSessionName</code> parameter and the token carries no <code>role_session_name</code> claim, or when the two disagree.</p> <p>The <code>role_session_name</code> claim must meet the same length and character constraints as the <code>RoleSessionName</code> parameter. STS returns <code>InvalidIdentityToken</code> when the claim falls outside them.</p> <p>For security purposes, administrators can view this field in <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/cloudtrail-integration.html#cloudtrail-integration_signin-tempcreds">CloudTrail logs</a> to help identify who performed an action in Amazon Web Services. Your administrator might require that you specify your user name as the session name when you assume the role. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_rolesessionname"> <code>sts:RoleSessionName</code> </a>.</p> <p>The regex used to validate this parameter is a string of characters consisting of upper- and lower-case alphanumeric characters with no spaces. You can also include underscores or any of the following characters: =,.@-</p>"""
    web_identity_token: "capo_sts.types.client_token_type.clientTokenType"
    """<p>The OAuth 2.0 access token or OpenID Connect ID token that is provided by the identity provider. Your application must get this token by authenticating the user who is using your application with a web identity provider before the application makes an <code>AssumeRoleWithWebIdentity</code> call. Timestamps in the token must be formatted as either an integer or a long integer. Tokens must be signed using either RSA keys (RS256, RS384, or RS512) or ECDSA keys (ES256, ES384, or ES512).</p>"""
    provider_id: NotRequired["capo_sts.types.url_type.urlType"]
    """<p>The fully qualified host component of the domain name of the OAuth 2.0 identity provider. Do not specify this value for an OpenID Connect identity provider.</p> <p>Currently <code>www.amazon.com</code> and <code>graph.facebook.com</code> are the only supported identity providers for OAuth 2.0 access tokens. Do not include URL schemes and port numbers.</p> <p>Do not specify this value for OpenID Connect ID tokens.</p>"""
    policy_arns: NotRequired[
        "capo_sts.types.policy_descriptor_list_type.policyDescriptorListType"
    ]
    """<p>The Amazon Resource Names (ARNs) of the IAM managed policies that you want to use as managed session policies. The policies must exist in the same account as the role.</p> <p>This parameter is optional. You can provide up to 10 managed policy ARNs. However, the plaintext that you use for both inline and managed session policies can't exceed 2,048 characters. For more information about ARNs, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces</a> in the Amazon Web Services General Reference.</p> <p>Passing policies to this operation returns new temporary credentials. The resulting session's permissions are the intersection of the role's identity-based policy and the session policies. You can use the role's temporary credentials in subsequent Amazon Web Services API calls to access resources in the account that owns the role. You cannot use session policies to grant more permissions than those allowed by the identity-based policy of the role that is being assumed. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session">Session Policies</a> in the <i>IAM User Guide</i>.</p>"""
    policy: NotRequired[
        "capo_sts.types.session_policy_document_type.sessionPolicyDocumentType"
    ]
    r"""<p>An IAM policy in JSON format that you want to use as an inline session policy.</p> <p>This parameter is optional. Passing policies to this operation returns new temporary credentials. The resulting session's permissions are the intersection of the role's identity-based policy and the session policies. You can use the role's temporary credentials in subsequent Amazon Web Services API calls to access resources in the account that owns the role. You cannot use session policies to grant more permissions than those allowed by the identity-based policy of the role that is being assumed. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session">Session Policies</a> in the <i>IAM User Guide</i>.</p> <p>The plaintext that you use for both inline and managed session policies can't exceed 2,048 characters. The JSON policy characters can be any ASCII character from the space character to the end of the valid character list (\u0020 through \u00FF). It can also include the tab (\u0009), linefeed (\u000A), and carriage return (\u000D) characters.</p> <p>For more information about role session permissions, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session">Session policies</a>.</p>"""
    duration_seconds: NotRequired[
        "capo_sts.types.role_duration_seconds_type.roleDurationSecondsType"
    ]
    """<p>The duration, in seconds, of the role session. The value can range from 900 seconds (15 minutes) up to the maximum session duration setting for the role. This setting can have a value from 1 hour to 12 hours. If you specify a value higher than this setting, the operation fails. For example, if you specify a session duration of 12 hours, but your administrator set the maximum session duration to 6 hours, your operation fails. To learn how to view the maximum value for your role, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use.html#id_roles_use_view-role-max-session">View the Maximum Session Duration Setting for a Role</a> in the <i>IAM User Guide</i>.</p> <p>By default, the value is set to <code>3600</code> seconds. </p> <p>Your identity provider can limit the session instead, by including the <code>https://aws.amazon.com/session_duration</code> claim in the identity token. When the token carries that claim, STS uses the lower of the claim and the duration the request asks for, so the <code>session_duration</code> claim can shorten a session but never lengthen one. Because this operation defaults to one hour, a claim above <code>3600</code> has no effect on a request that omits the <code>DurationSeconds</code> parameter.</p> <p>The <code>session_duration</code> claim must be a whole number of seconds from 900 seconds (15 minutes) to 43200 seconds (12 hours), supplied either as a JSON number or as a numeric string. STS returns <code>InvalidIdentityToken</code> when the claim falls outside that range or is not a whole number.</p> <note> <p>The <code>DurationSeconds</code> parameter is separate from the duration of a console session that you might request using the returned credentials. The request to the federation endpoint for a console sign-in token takes a <code>SessionDuration</code> parameter that specifies the maximum length of the console session. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_enable-console-custom-url.html">Creating a URL that Enables Federated Users to Access the Amazon Web Services Management Console</a> in the <i>IAM User Guide</i>.</p> </note>"""
    minimum_session_token_size: NotRequired[
        "capo_sts.types.minimum_session_token_size_type.minimumSessionTokenSizeType"
    ]


# --- awsQuery ser/de ---
def serialize_query(
    value: AssumeRoleWithWebIdentityRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}RoleArn", str(value["role_arn"])))
    if "role_session_name" in value:
        pairs.append((f"{key_prefix}RoleSessionName", str(value["role_session_name"])))
    pairs.append((f"{key_prefix}WebIdentityToken", str(value["web_identity_token"])))
    if "provider_id" in value:
        pairs.append((f"{key_prefix}ProviderId", str(value["provider_id"])))
    if "policy_arns" in value:
        import capo_sts.types.policy_descriptor_list_type

        capo_sts.types.policy_descriptor_list_type.serialize_query(
            value["policy_arns"], pairs, f"{key_prefix}PolicyArns"
        )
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


def deserialize_query(el: Element) -> AssumeRoleWithWebIdentityRequest:
    out: AssumeRoleWithWebIdentityRequest = {}  # type: ignore[typeddict-item]
    child_role_arn = el.find("RoleArn")
    if child_role_arn is not None:
        out["role_arn"] = str(child_role_arn.text or "")
    else:
        out["role_arn"] = ""
    child_role_session_name = el.find("RoleSessionName")
    if child_role_session_name is not None:
        out["role_session_name"] = str(child_role_session_name.text or "")
    child_web_identity_token = el.find("WebIdentityToken")
    if child_web_identity_token is not None:
        out["web_identity_token"] = str(child_web_identity_token.text or "")
    else:
        out["web_identity_token"] = ""
    child_provider_id = el.find("ProviderId")
    if child_provider_id is not None:
        out["provider_id"] = str(child_provider_id.text or "")
    child_policy_arns = el.find("PolicyArns")
    if child_policy_arns is not None:
        import capo_sts.types.policy_descriptor_list_type

        out["policy_arns"] = (
            capo_sts.types.policy_descriptor_list_type.deserialize_query(
                child_policy_arns
            )
        )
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
    return out


def redact_sensitive(value: AssumeRoleWithWebIdentityRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "web_identity_token" in value:
        out["web_identity_token"] = "*** Sensitive Data Redacted ***"
    return out
