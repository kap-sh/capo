"""Generated from Smithy shape ``com.amazonaws.amp#CreateQueryLoggingConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_amp.errors import DeserializationError

if TYPE_CHECKING:
    import capo_amp.types.query_logging_configuration_status


class CreateQueryLoggingConfigurationResponse(TypedDict, closed=True):
    status: "capo_amp.types.query_logging_configuration_status.QueryLoggingConfigurationStatus"
    """<p>The current status of the query logging configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateQueryLoggingConfigurationResponse:
    out: CreateQueryLoggingConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_amp.types.query_logging_configuration_status

        out["status"] = (
            capo_amp.types.query_logging_configuration_status._deserialize_json(
                data["status"]
            )
        )
    else:
        raise DeserializationError(
            "CreateQueryLoggingConfigurationResponse.status required"
        )
    return out
