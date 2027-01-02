"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#SetRiskConfigurationResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_cognito_identity_provider.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.risk_configuration_type


class SetRiskConfigurationResponse(TypedDict, closed=True):
    risk_configuration: "capo_cognito_identity_provider.types.risk_configuration_type.RiskConfigurationType"
    """<p>The API response that contains the risk configuration that you set and the timestamp of the most recent change.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SetRiskConfigurationResponse:
    out: SetRiskConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("RiskConfiguration") is not None:
        import capo_cognito_identity_provider.types.risk_configuration_type

        out["risk_configuration"] = (
            capo_cognito_identity_provider.types.risk_configuration_type._deserialize_aws_json_1_1(
                data["RiskConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "SetRiskConfigurationResponse.risk_configuration required"
        )
    return out


def _redact_sensitive(value: SetRiskConfigurationResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "risk_configuration" in value:
        import capo_cognito_identity_provider.types.risk_configuration_type

        out["risk_configuration"] = (
            capo_cognito_identity_provider.types.risk_configuration_type._redact_sensitive(
                value["risk_configuration"]
            )
        )
    return out
