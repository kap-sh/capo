"""Generated from Smithy shape ``com.amazonaws.opensearch#CognitoOptionsStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_opensearch.errors import DeserializationError

if TYPE_CHECKING:
    import capo_opensearch.types.cognito_options
    import capo_opensearch.types.option_status


class CognitoOptionsStatus(TypedDict, closed=True):
    options: "capo_opensearch.types.cognito_options.CognitoOptions"
    """<p>Cognito options for the specified domain.</p>"""
    status: "capo_opensearch.types.option_status.OptionStatus"
    """<p>The status of the Cognito options for the specified domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CognitoOptionsStatus:
    out: CognitoOptionsStatus = {}  # type: ignore[typeddict-item]
    if data.get("Options") is not None:
        import capo_opensearch.types.cognito_options

        out["options"] = capo_opensearch.types.cognito_options._deserialize_json(
            data["Options"]
        )
    else:
        raise DeserializationError("CognitoOptionsStatus.options required")
    if data.get("Status") is not None:
        import capo_opensearch.types.option_status

        out["status"] = capo_opensearch.types.option_status._deserialize_json(
            data["Status"]
        )
    else:
        raise DeserializationError("CognitoOptionsStatus.status required")
    return out
