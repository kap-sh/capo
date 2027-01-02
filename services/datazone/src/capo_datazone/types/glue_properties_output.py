"""Generated from Smithy shape ``com.amazonaws.datazone#GluePropertiesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.connection_status


class GluePropertiesOutput(TypedDict, closed=True):
    status: NotRequired["capo_datazone.types.connection_status.ConnectionStatus"]
    """<p>The status of a connection.</p>"""
    error_message: NotRequired["str"]
    """<p>The error message generated if the action is not completed successfully.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GluePropertiesOutput:
    out: GluePropertiesOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_datazone.types.connection_status

        out["status"] = capo_datazone.types.connection_status._deserialize_json(
            data["status"]
        )
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
