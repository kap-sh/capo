"""Generated from Smithy shape ``com.amazonaws.iot#ResourceIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.aws_account_id
    import capo_iot.types.certificate_arn
    import capo_iot.types.certificate_id
    import capo_iot.types.client_id
    import capo_iot.types.cognito_identity_pool_id
    import capo_iot.types.issuer_certificate_identifier
    import capo_iot.types.policy_version_identifier
    import capo_iot.types.role_alias_arn
    import capo_iot.types.role_arn


class ResourceIdentifier(TypedDict, closed=True):
    device_certificate_id: NotRequired["capo_iot.types.certificate_id.CertificateId"]
    """<p>The ID of the certificate attached to the resource.</p>"""
    ca_certificate_id: NotRequired["capo_iot.types.certificate_id.CertificateId"]
    """<p>The ID of the CA certificate used to authorize the certificate.</p>"""
    cognito_identity_pool_id: NotRequired[
        "capo_iot.types.cognito_identity_pool_id.CognitoIdentityPoolId"
    ]
    """<p>The ID of the Amazon Cognito identity pool.</p>"""
    client_id: NotRequired["capo_iot.types.client_id.ClientId"]
    """<p>The client ID.</p>"""
    policy_version_identifier: NotRequired[
        "capo_iot.types.policy_version_identifier.PolicyVersionIdentifier"
    ]
    """<p>The version of the policy associated with the resource.</p>"""
    account: NotRequired["capo_iot.types.aws_account_id.AwsAccountId"]
    """<p>The account with which the resource is associated.</p>"""
    iam_role_arn: NotRequired["capo_iot.types.role_arn.RoleArn"]
    """<p>The ARN of the IAM role that has overly permissive actions.</p>"""
    role_alias_arn: NotRequired["capo_iot.types.role_alias_arn.RoleAliasArn"]
    """<p>The ARN of the role alias that has overly permissive actions.</p>"""
    issuer_certificate_identifier: NotRequired[
        "capo_iot.types.issuer_certificate_identifier.IssuerCertificateIdentifier"
    ]
    """<p>The issuer certificate identifier.</p>"""
    device_certificate_arn: NotRequired["capo_iot.types.certificate_arn.CertificateArn"]
    """<p>The ARN of the identified device certificate.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceIdentifier) -> dict:
    out: dict = {}
    if "device_certificate_id" in value:
        out["deviceCertificateId"] = value["device_certificate_id"]
    if "ca_certificate_id" in value:
        out["caCertificateId"] = value["ca_certificate_id"]
    if "cognito_identity_pool_id" in value:
        out["cognitoIdentityPoolId"] = value["cognito_identity_pool_id"]
    if "client_id" in value:
        out["clientId"] = value["client_id"]
    if "policy_version_identifier" in value:
        import capo_iot.types.policy_version_identifier

        out["policyVersionIdentifier"] = (
            capo_iot.types.policy_version_identifier._serialize_json(
                value["policy_version_identifier"]
            )
        )
    if "account" in value:
        out["account"] = value["account"]
    if "iam_role_arn" in value:
        out["iamRoleArn"] = value["iam_role_arn"]
    if "role_alias_arn" in value:
        out["roleAliasArn"] = value["role_alias_arn"]
    if "issuer_certificate_identifier" in value:
        import capo_iot.types.issuer_certificate_identifier

        out["issuerCertificateIdentifier"] = (
            capo_iot.types.issuer_certificate_identifier._serialize_json(
                value["issuer_certificate_identifier"]
            )
        )
    if "device_certificate_arn" in value:
        out["deviceCertificateArn"] = value["device_certificate_arn"]
    return out


def _deserialize_json(data: dict) -> ResourceIdentifier:
    out: ResourceIdentifier = {}  # type: ignore[typeddict-item]
    if data.get("deviceCertificateId") is not None:
        out["device_certificate_id"] = data["deviceCertificateId"]
    if data.get("caCertificateId") is not None:
        out["ca_certificate_id"] = data["caCertificateId"]
    if data.get("cognitoIdentityPoolId") is not None:
        out["cognito_identity_pool_id"] = data["cognitoIdentityPoolId"]
    if data.get("clientId") is not None:
        out["client_id"] = data["clientId"]
    if data.get("policyVersionIdentifier") is not None:
        import capo_iot.types.policy_version_identifier

        out["policy_version_identifier"] = (
            capo_iot.types.policy_version_identifier._deserialize_json(
                data["policyVersionIdentifier"]
            )
        )
    if data.get("account") is not None:
        out["account"] = data["account"]
    if data.get("iamRoleArn") is not None:
        out["iam_role_arn"] = data["iamRoleArn"]
    if data.get("roleAliasArn") is not None:
        out["role_alias_arn"] = data["roleAliasArn"]
    if data.get("issuerCertificateIdentifier") is not None:
        import capo_iot.types.issuer_certificate_identifier

        out["issuer_certificate_identifier"] = (
            capo_iot.types.issuer_certificate_identifier._deserialize_json(
                data["issuerCertificateIdentifier"]
            )
        )
    if data.get("deviceCertificateArn") is not None:
        out["device_certificate_arn"] = data["deviceCertificateArn"]
    return out
