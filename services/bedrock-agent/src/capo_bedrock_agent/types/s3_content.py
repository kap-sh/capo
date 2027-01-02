"""Generated from Smithy shape ``com.amazonaws.bedrockagent#S3Content``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.s3_location


class S3Content(TypedDict, closed=True):
    s3_location: "capo_bedrock_agent.types.s3_location.S3Location"
    """<p>The S3 location of the file containing the content to ingest.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: S3Content) -> dict:
    out: dict = {}
    import capo_bedrock_agent.types.s3_location

    out["s3Location"] = capo_bedrock_agent.types.s3_location._serialize_json(
        value["s3_location"]
    )
    return out
