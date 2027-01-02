"""Generated from Smithy shape ``com.amazonaws.appflow#UpdateConnectorRegistrationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.arn


class UpdateConnectorRegistrationResponse(TypedDict, closed=True):
    connector_arn: NotRequired["capo_appflow.types.arn.ARN"]
    """<p>The ARN of the connector being updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateConnectorRegistrationResponse:
    out: UpdateConnectorRegistrationResponse = {}  # type: ignore[typeddict-item]
    if data.get("connectorArn") is not None:
        out["connector_arn"] = data["connectorArn"]
    return out
