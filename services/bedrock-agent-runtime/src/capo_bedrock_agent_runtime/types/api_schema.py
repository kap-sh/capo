"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#APISchema``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime.errors import SerializationError
from capo_bedrock_agent_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.payload
    import capo_bedrock_agent_runtime.types.s3_identifier


class APISchemaS3Member(TypedDict, closed=True):
    s3: "capo_bedrock_agent_runtime.types.s3_identifier.S3Identifier"


class APISchemaPayloadMember(TypedDict, closed=True):
    payload: "capo_bedrock_agent_runtime.types.payload.Payload"


APISchema: TypeAlias = APISchemaS3Member | APISchemaPayloadMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: APISchema) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"APISchema: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "s3" in value:
        import capo_bedrock_agent_runtime.types.s3_identifier

        return {
            "s3": capo_bedrock_agent_runtime.types.s3_identifier._serialize_json(
                value["s3"]
            )
        }
    elif "payload" in value:
        return {"payload": value["payload"]}
    else:
        raise SerializationError("APISchema: no variant present")


def _redact_sensitive(value: APISchema) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "payload" in value:
        out["payload"] = "*** Sensitive Data Redacted ***"
    return out
