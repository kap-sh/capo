"""Generated from Smithy shape ``com.amazonaws.sts#OriginIdentity``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_sts._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sts.types.arn_type
    import capo_sts.types.origin_identity_issuer_type
    import capo_sts.types.origin_identity_subject_type
    import capo_sts.types.origin_identity_subject_type_type


class OriginIdentity(TypedDict, closed=True):
    subject: NotRequired[
        "capo_sts.types.origin_identity_subject_type.originIdentitySubjectType"
    ]
    """<p>The value of the <code>aws:OriginIdentity/Subject</code> key: the end user's identifier, taken from the token claim that the context provider maps as the subject.</p>"""
    subject_type: NotRequired[
        "capo_sts.types.origin_identity_subject_type_type.originIdentitySubjectTypeType"
    ]
    """<p>The value of the <code>aws:OriginIdentity/SubjectType</code> key, which indicates whether the end user is a person (<code>user</code>) or a non-human caller such as an application or service (<code>workload</code>).</p>"""
    issuer: NotRequired[
        "capo_sts.types.origin_identity_issuer_type.originIdentityIssuerType"
    ]
    """<p>The value of the <code>aws:OriginIdentity/Issuer</code> key. For <code>AssumeRoleWithWebIdentity</code>, this is the <code>iss</code> claim of the token without the <code>https://</code> prefix. For <code>AssumeRoleWithSAML</code>, this is a hash of the key that signed the SAML assertion, not the <code>Issuer</code> element of the assertion.</p>"""
    federated_provider_arn: NotRequired["capo_sts.types.arn_type.arnType"]
    """<p>The value of the <code>aws:OriginIdentity/FederatedProviderArn</code> key: the ARN of the IAM identity provider that the request federated through.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: OriginIdentity, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "subject" in value:
        pairs.append((f"{key_prefix}Subject", str(value["subject"])))
    if "subject_type" in value:
        pairs.append((f"{key_prefix}SubjectType", str(value["subject_type"])))
    if "issuer" in value:
        pairs.append((f"{key_prefix}Issuer", str(value["issuer"])))
    if "federated_provider_arn" in value:
        pairs.append(
            (f"{key_prefix}FederatedProviderArn", str(value["federated_provider_arn"]))
        )


def deserialize_query(el: Element) -> OriginIdentity:
    out: OriginIdentity = {}  # type: ignore[typeddict-item]
    child_subject = el.find("Subject")
    if child_subject is not None:
        out["subject"] = str(child_subject.text or "")
    child_subject_type = el.find("SubjectType")
    if child_subject_type is not None:
        out["subject_type"] = str(child_subject_type.text or "")
    child_issuer = el.find("Issuer")
    if child_issuer is not None:
        out["issuer"] = str(child_issuer.text or "")
    child_federated_provider_arn = el.find("FederatedProviderArn")
    if child_federated_provider_arn is not None:
        out["federated_provider_arn"] = str(child_federated_provider_arn.text or "")
    return out


def redact_sensitive(value: OriginIdentity) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "subject" in value:
        out["subject"] = "*** Sensitive Data Redacted ***"
    if "subject_type" in value:
        out["subject_type"] = "*** Sensitive Data Redacted ***"
    if "issuer" in value:
        out["issuer"] = "*** Sensitive Data Redacted ***"
    return out
