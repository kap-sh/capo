"""Generated from Smithy shape ``com.amazonaws.bedrockagent#IntermediateStorage``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bedrock_agent.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agent.types.s3_location


class IntermediateStorage(TypedDict, closed=True):
    s3_location: "capo_bedrock_agent.types.s3_location.S3Location"
    """<p>An S3 bucket path.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IntermediateStorage) -> dict:
    out: dict = {}
    import capo_bedrock_agent.types.s3_location

    out["s3Location"] = capo_bedrock_agent.types.s3_location._serialize_json(
        value["s3_location"]
    )
    return out


def _deserialize_json(data: dict) -> IntermediateStorage:
    out: IntermediateStorage = {}  # type: ignore[typeddict-item]
    if data.get("s3Location") is not None:
        import capo_bedrock_agent.types.s3_location

        out["s3_location"] = capo_bedrock_agent.types.s3_location._deserialize_json(
            data["s3Location"]
        )
    else:
        raise DeserializationError("IntermediateStorage.s3_location required")
    return out
