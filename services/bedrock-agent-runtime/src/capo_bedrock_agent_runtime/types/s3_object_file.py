"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#S3ObjectFile``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.s3_uri


class S3ObjectFile(TypedDict, closed=True):
    uri: "capo_bedrock_agent_runtime.types.s3_uri.S3Uri"
    """<p>The uri of the s3 object.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: S3ObjectFile) -> dict:
    out: dict = {}
    out["uri"] = value["uri"]
    return out
