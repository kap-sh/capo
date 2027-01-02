"""Generated from Smithy shape ``com.amazonaws.bedrock#PutModelInvocationLoggingConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.logging_config


class PutModelInvocationLoggingConfigurationRequest(TypedDict, closed=True):
    logging_config: "capo_bedrock.types.logging_config.LoggingConfig"
    """<p>The logging configuration values to set.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutModelInvocationLoggingConfigurationRequest) -> dict:
    out: dict = {}
    import capo_bedrock.types.logging_config

    out["loggingConfig"] = capo_bedrock.types.logging_config._serialize_json(
        value["logging_config"]
    )
    return out
