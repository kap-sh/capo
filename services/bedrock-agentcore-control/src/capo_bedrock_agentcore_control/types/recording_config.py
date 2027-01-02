"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#RecordingConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.s3_location


class RecordingConfig(TypedDict, closed=True):
    enabled: "bool"
    """<p>Indicates whether recording is enabled for the browser. When set to true, browser sessions are recorded.</p>"""
    s3_location: NotRequired[
        "capo_bedrock_agentcore_control.types.s3_location.S3Location"
    ]
    """<p>The Amazon S3 location where browser recordings are stored. This location contains the recorded browser sessions.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RecordingConfig) -> dict:
    out: dict = {}
    out["enabled"] = value.get("enabled", False)
    if "s3_location" in value:
        import capo_bedrock_agentcore_control.types.s3_location

        out["s3Location"] = (
            capo_bedrock_agentcore_control.types.s3_location._serialize_json(
                value["s3_location"]
            )
        )
    return out


def _deserialize_json(data: dict) -> RecordingConfig:
    out: RecordingConfig = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    else:
        out["enabled"] = False
    if data.get("s3Location") is not None:
        import capo_bedrock_agentcore_control.types.s3_location

        out["s3_location"] = (
            capo_bedrock_agentcore_control.types.s3_location._deserialize_json(
                data["s3Location"]
            )
        )
    return out
