"""Generated from Smithy shape ``com.amazonaws.wafregional#GetLoggingConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.logging_configuration


class GetLoggingConfigurationResponse(TypedDict, closed=True):
    logging_configuration: NotRequired[
        "capo_waf_regional.types.logging_configuration.LoggingConfiguration"
    ]
    """<p>The <a>LoggingConfiguration</a> for the specified web ACL.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetLoggingConfigurationResponse:
    out: GetLoggingConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("LoggingConfiguration") is not None:
        import capo_waf_regional.types.logging_configuration

        out["logging_configuration"] = (
            capo_waf_regional.types.logging_configuration._deserialize_aws_json_1_1(
                data["LoggingConfiguration"]
            )
        )
    return out
