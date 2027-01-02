"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessRemoteMcpOutboundAuth``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.iam_credential_provider


class HarnessRemoteMcpOutboundAuthAwsIamMember(TypedDict, closed=True):
    awsIam: "capo_bedrock_agentcore.types.iam_credential_provider.IamCredentialProvider"


class HarnessRemoteMcpOutboundAuthNoneMember(TypedDict, closed=True):
    none: "None"


HarnessRemoteMcpOutboundAuth: TypeAlias = (
    HarnessRemoteMcpOutboundAuthAwsIamMember
    | HarnessRemoteMcpOutboundAuthNoneMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessRemoteMcpOutboundAuth) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"HarnessRemoteMcpOutboundAuth: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "awsIam" in value:
        import capo_bedrock_agentcore.types.iam_credential_provider

        return {
            "awsIam": capo_bedrock_agentcore.types.iam_credential_provider._serialize_json(
                value["awsIam"]
            )
        }
    elif "none" in value:
        return {"none": {}}
    else:
        raise SerializationError("HarnessRemoteMcpOutboundAuth: no variant present")
