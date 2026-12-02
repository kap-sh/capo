"""Generated from Smithy shape ``com.amazonaws.sts#GetWebIdentityTokenRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_sts._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sts.types.jwt_algorithm_type
    import capo_sts.types.tag_list_type
    import capo_sts.types.web_identity_token_audience_list_type
    import capo_sts.types.web_identity_token_duration_seconds_type
    import capo_sts.types.web_identity_token_scope_type
    import capo_sts.types.web_identity_token_subject_mode_type
    import capo_sts.types.web_identity_token_type_type


class GetWebIdentityTokenRequest(TypedDict, closed=True):
    audience: "capo_sts.types.web_identity_token_audience_list_type.webIdentityTokenAudienceListType"
    """<p>The intended recipient of the web identity token. This value populates the <code>aud</code> claim in the JWT and should identify the service or application that will validate and use the token. The external service should verify this claim to ensure the token was intended for their use.</p> <p>If you set <code>TokenType</code> to <code>JWT_SVID</code>, you must specify exactly one audience.</p>"""
    duration_seconds: NotRequired[
        "capo_sts.types.web_identity_token_duration_seconds_type.webIdentityTokenDurationSecondsType"
    ]
    """<p>The duration, in seconds, for which the JSON Web Token (JWT) will remain valid. The value can range from 60 seconds (1 minute) to 3600 seconds (1 hour). If not specified, the default duration is 300 seconds (5 minutes). The token is designed to be short-lived and should be used for proof of identity, then exchanged for credentials or short-lived tokens in the external service.</p> <p>The token can't remain valid after the calling session expires. If the requested duration ends after the calling session expires, Amazon Web Services STS rejects the request with <code>SessionDurationEscalationException</code>. This applies to both token types. A certificate from <a>GetCertificate</a>, in contrast, can remain valid after the session that requested it expires.</p>"""
    signing_algorithm: "capo_sts.types.jwt_algorithm_type.jwtAlgorithmType"
    """<p>The cryptographic algorithm to use for signing the JSON Web Token (JWT). Valid values are RS256 (RSA with SHA-256) and ES384 (ECDSA using P-384 curve with SHA-384). You can use either algorithm with both token types, <code>AWSIdentity</code> and <code>JWT_SVID</code>.</p>"""
    scope: NotRequired[
        "capo_sts.types.web_identity_token_scope_type.webIdentityTokenScopeType"
    ]
    r"""<p>One or more OAuth 2.0 scope values to include in the JSON Web Token (JWT). Amazon Web Services STS copies the value exactly as you send it into the top-level <code>scope</code> claim of the token. If you don't specify <code>Scope</code>, the token doesn't include a <code>scope</code> claim.</p> <p>Separate multiple values with a single space, as defined in <a href="https://www.rfc-editor.org/rfc/rfc6749#section-3.3">RFC 6749, section 3.3</a> on the IETF website. Don't begin or end <code>Scope</code> with a space. Each scope value can contain printable ASCII characters except spaces, double quotation marks (<code>"</code>), commas (<code>,</code>), and backslashes (<code>\</code>).</p> <p>You can't repeat a scope value. Scope values are case sensitive. This means that <code>read</code> and <code>READ</code> are separate values.</p> <p> <code>Scope</code> and <code>TokenType</code> are mutually exclusive. If you specify both, Amazon Web Services STS rejects the request with a validation error, whichever value of <code>TokenType</code> you specify.</p> <p>You can specify <code>Scope</code> only when <code>SubjectMode</code> is <code>OriginIdentity</code> and you request exactly one audience. To specify <code>Scope</code>, the calling principal must have permission for the <code>sts:SetWebIdentityTokenScope</code> action in addition to <code>sts:GetWebIdentityToken</code>. You can use the multivalued <code>sts:IdentityTokenScope</code> condition key in a policy to control which scope values a principal can request.</p>"""
    subject_mode: NotRequired[
        "capo_sts.types.web_identity_token_subject_mode_type.webIdentityTokenSubjectModeType"
    ]
    """<p>Specifies which identity STS puts in the <code>sub</code> (subject) claim of the JSON Web Token (JWT). Valid values are <code>AWSIdentity</code> and <code>OriginIdentity</code>. If you don't specify a value, Amazon Web Services STS uses <code>AWSIdentity</code>.</p> <p> <code>SubjectMode</code> and <code>TokenType</code> are mutually exclusive. If you specify both, Amazon Web Services STS rejects the request with a validation error, whichever value of <code>TokenType</code> you specify.</p> <ul> <li> <p> <code>AWSIdentity</code> – The <code>sub</code> claim contains the ARN of the calling Amazon Web Services principal.</p> </li> <li> <p> <code>OriginIdentity</code> – The <code>sub</code> claim contains the value of the <code>aws:OriginIdentity/Subject</code> key in the trusted identity propagation context of the calling session. For example, this can identify the human user or workload on whose behalf the calling session acts. Amazon Web Services STS also adds a <code>subject_mode</code> claim to the token.</p> <p>To use <code>OriginIdentity</code>, the trusted identity propagation context of the calling session must contain the <code>aws:OriginIdentity/Subject</code> key and either the <code>aws:OriginIdentity/Issuer</code> key or the <code>aws:OriginIdentity/FederatedProviderArn</code> key. If it doesn't, or if the subject is blank, Amazon Web Services STS rejects the request with a validation error.</p> <p>Amazon Web Services STS denies the request if the subject begins with the text <code>arn:</code>, in any combination of uppercase and lowercase letters. Amazon Web Services STS also denies the request if the subject begins or ends with a space, or contains a control, format, or separator character other than a space.</p> </li> </ul> <p>You can use the <code>sts:SubjectMode</code> condition key in a policy to control which subject modes a principal can request.</p>"""
    tags: NotRequired["capo_sts.types.tag_list_type.tagListType"]
    """<p>An optional list of tags to include in the JSON Web Token (JWT). These tags are added as custom claims to the JWT and can be used by the downstream service for authorization decisions. </p> <p>You can't specify <code>Tags</code> if you set <code>TokenType</code> to <code>JWT_SVID</code>.</p>"""
    token_type: NotRequired[
        "capo_sts.types.web_identity_token_type_type.webIdentityTokenTypeType"
    ]
    """<p>The type of token to return. Valid values are <code>AWSIdentity</code> and <code>JWT_SVID</code>. If you don't specify a value, Amazon Web Services STS uses <code>AWSIdentity</code>. Each value returns the following type of token:</p> <dl> <dt>AWSIdentity</dt> <dd> <p>A JSON Web Token (JWT) that represents the calling Amazon Web Services identity. You can verify it with the keys at the issuer's JSON Web Key Set (JWKS) endpoint.</p> </dd> <dt>JWT_SVID</dt> <dd> <p>A JWT SPIFFE Verifiable Identity Document (JWT-SVID) for the workload identity of the calling session. You can request a JWT-SVID only with temporary credentials for a role session that has a workload identity, and the workload identity provider must use the SPIFFE naming scheme. Amazon Web Services STS sets the <code>sub</code> claim to the SPIFFE ID of the workload and the <code>iss</code> claim from the workload identity provider. You can't set either value in the request. You can verify a JWT-SVID through OIDC discovery from its <code>iss</code> claim, or with the trust bundle that <code>GetTrustBundles</code> returns.</p> <p>With <code>JWT_SVID</code>, you must specify exactly one audience, and you can't specify <code>Tags</code>.</p> </dd> </dl> <p> <code>TokenType</code> is mutually exclusive with <code>SubjectMode</code> and <code>Scope</code>. If you specify <code>TokenType</code>, with either value, and also specify <code>SubjectMode</code> or <code>Scope</code>, Amazon Web Services STS rejects the request with a validation error.</p> <p>You can use the <code>sts:TokenType</code> condition key in a policy to control which token types a principal can request.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: GetWebIdentityTokenRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    import capo_sts.types.web_identity_token_audience_list_type

    capo_sts.types.web_identity_token_audience_list_type.serialize_query(
        value["audience"], pairs, f"{key_prefix}Audience"
    )
    if "duration_seconds" in value:
        pairs.append((f"{key_prefix}DurationSeconds", str(value["duration_seconds"])))
    pairs.append((f"{key_prefix}SigningAlgorithm", str(value["signing_algorithm"])))
    if "scope" in value:
        pairs.append((f"{key_prefix}Scope", str(value["scope"])))
    if "subject_mode" in value:
        import capo_sts.types.web_identity_token_subject_mode_type

        capo_sts.types.web_identity_token_subject_mode_type.serialize_query(
            value["subject_mode"], pairs, f"{key_prefix}SubjectMode"
        )
    if "tags" in value:
        import capo_sts.types.tag_list_type

        capo_sts.types.tag_list_type.serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
    if "token_type" in value:
        import capo_sts.types.web_identity_token_type_type

        capo_sts.types.web_identity_token_type_type.serialize_query(
            value["token_type"], pairs, f"{key_prefix}TokenType"
        )


def deserialize_query(el: Element) -> GetWebIdentityTokenRequest:
    out: GetWebIdentityTokenRequest = {}  # type: ignore[typeddict-item]
    child_audience = el.find("Audience")
    if child_audience is not None:
        import capo_sts.types.web_identity_token_audience_list_type

        out["audience"] = (
            capo_sts.types.web_identity_token_audience_list_type.deserialize_query(
                child_audience
            )
        )
    else:
        out["audience"] = []
    child_duration_seconds = el.find("DurationSeconds")
    if child_duration_seconds is not None:
        out["duration_seconds"] = int(child_duration_seconds.text or "")
    child_signing_algorithm = el.find("SigningAlgorithm")
    if child_signing_algorithm is not None:
        out["signing_algorithm"] = str(child_signing_algorithm.text or "")
    else:
        out["signing_algorithm"] = ""
    child_scope = el.find("Scope")
    if child_scope is not None:
        out["scope"] = str(child_scope.text or "")
    child_subject_mode = el.find("SubjectMode")
    if child_subject_mode is not None:
        import capo_sts.types.web_identity_token_subject_mode_type

        out["subject_mode"] = (
            capo_sts.types.web_identity_token_subject_mode_type.deserialize_query(
                child_subject_mode
            )
        )
    child_tags = el.find("Tags")
    if child_tags is not None:
        import capo_sts.types.tag_list_type

        out["tags"] = capo_sts.types.tag_list_type.deserialize_query(child_tags)
    child_token_type = el.find("TokenType")
    if child_token_type is not None:
        import capo_sts.types.web_identity_token_type_type

        out["token_type"] = (
            capo_sts.types.web_identity_token_type_type.deserialize_query(
                child_token_type
            )
        )
    return out
