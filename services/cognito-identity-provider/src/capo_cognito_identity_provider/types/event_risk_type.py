"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#EventRiskType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.risk_decision_type
    import capo_cognito_identity_provider.types.risk_level_type
    import capo_cognito_identity_provider.types.wrapped_boolean_type


class EventRiskType(TypedDict, closed=True):
    risk_decision: NotRequired[
        "capo_cognito_identity_provider.types.risk_decision_type.RiskDecisionType"
    ]
    """<p>The action taken by adaptive authentication. If <code>NoRisk</code>, your user pool took no action. If <code>AccountTakeover</code>, your user pool applied the adaptive authentication automated response that you configured. If <code>Block</code>, your user pool prevented the attempt.</p>"""
    risk_level: NotRequired[
        "capo_cognito_identity_provider.types.risk_level_type.RiskLevelType"
    ]
    """<p>The risk level that adaptive authentication assessed for the authentication event.</p>"""
    compromised_credentials_detected: NotRequired[
        "capo_cognito_identity_provider.types.wrapped_boolean_type.WrappedBooleanType"
    ]
    """<p>Indicates whether compromised credentials were detected during an authentication event.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EventRiskType:
    out: EventRiskType = {}  # type: ignore[typeddict-item]
    if data.get("RiskDecision") is not None:
        import capo_cognito_identity_provider.types.risk_decision_type

        out["risk_decision"] = (
            capo_cognito_identity_provider.types.risk_decision_type._deserialize_aws_json_1_1(
                data["RiskDecision"]
            )
        )
    if data.get("RiskLevel") is not None:
        import capo_cognito_identity_provider.types.risk_level_type

        out["risk_level"] = (
            capo_cognito_identity_provider.types.risk_level_type._deserialize_aws_json_1_1(
                data["RiskLevel"]
            )
        )
    if data.get("CompromisedCredentialsDetected") is not None:
        out["compromised_credentials_detected"] = data["CompromisedCredentialsDetected"]
    return out
