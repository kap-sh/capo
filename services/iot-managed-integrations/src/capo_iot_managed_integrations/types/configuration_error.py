"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ConfigurationError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.configuration_error_code
    import capo_iot_managed_integrations.types.configuration_error_message


class ConfigurationError(TypedDict, closed=True):
    code: NotRequired[
        "capo_iot_managed_integrations.types.configuration_error_code.ConfigurationErrorCode"
    ]
    """<p>The error code returned when the default encryption configuration update fails.</p>"""
    message: NotRequired[
        "capo_iot_managed_integrations.types.configuration_error_message.ConfigurationErrorMessage"
    ]
    """<p>The error message returned when the default encryption configuration update fails.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConfigurationError:
    out: ConfigurationError = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
