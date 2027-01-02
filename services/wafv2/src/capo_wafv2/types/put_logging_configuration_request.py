"""Generated from Smithy shape ``com.amazonaws.wafv2#PutLoggingConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.logging_configuration


class PutLoggingConfigurationRequest(TypedDict, closed=True):
    logging_configuration: "capo_wafv2.types.logging_configuration.LoggingConfiguration"
    """<p></p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutLoggingConfigurationRequest) -> dict:
    out: dict = {}
    import capo_wafv2.types.logging_configuration

    out["LoggingConfiguration"] = (
        capo_wafv2.types.logging_configuration._serialize_aws_json_1_1(
            value["logging_configuration"]
        )
    )
    return out
