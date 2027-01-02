"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessGatewayOutboundAuth``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.o_auth_credential_provider


class HarnessGatewayOutboundAuthAwsIamMember(TypedDict, closed=True):
    awsIam: "None"


class HarnessGatewayOutboundAuthNoneMember(TypedDict, closed=True):
    none: "None"


class HarnessGatewayOutboundAuthOauthMember(TypedDict, closed=True):
    oauth: "capo_bedrock_agentcore.types.o_auth_credential_provider.OAuthCredentialProvider"


HarnessGatewayOutboundAuth: TypeAlias = (
    HarnessGatewayOutboundAuthAwsIamMember
    | HarnessGatewayOutboundAuthNoneMember
    | HarnessGatewayOutboundAuthOauthMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessGatewayOutboundAuth) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"HarnessGatewayOutboundAuth: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "awsIam" in value:
        return {"awsIam": {}}
    elif "none" in value:
        return {"none": {}}
    elif "oauth" in value:
        import capo_bedrock_agentcore.types.o_auth_credential_provider

        return {
            "oauth": capo_bedrock_agentcore.types.o_auth_credential_provider._serialize_json(
                value["oauth"]
            )
        }
    else:
        raise SerializationError("HarnessGatewayOutboundAuth: no variant present")


def _redact_sensitive(value: HarnessGatewayOutboundAuth) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "oauth" in value:
        import capo_bedrock_agentcore.types.o_auth_credential_provider

        out["oauth"] = (
            capo_bedrock_agentcore.types.o_auth_credential_provider._redact_sensitive(
                value["oauth"]
            )
        )
    return out
