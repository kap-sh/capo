"""Generated from Smithy shape ``com.amazonaws.eventbridge#ConnectionOAuthClientResponseParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridge.types.auth_header_parameters


class ConnectionOAuthClientResponseParameters(TypedDict, closed=True):
    client_id: NotRequired[
        "capo_eventbridge.types.auth_header_parameters.AuthHeaderParameters"
    ]
    """<p>The client ID associated with the response to the connection request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ConnectionOAuthClientResponseParameters:
    out: ConnectionOAuthClientResponseParameters = {}  # type: ignore[typeddict-item]
    if data.get("ClientID") is not None:
        out["client_id"] = data["ClientID"]
    return out
