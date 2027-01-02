"""Generated from Smithy shape ``com.amazonaws.appflow#UpdateConnectorProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.connector_profile_arn


class UpdateConnectorProfileResponse(TypedDict, closed=True):
    connector_profile_arn: NotRequired[
        "capo_appflow.types.connector_profile_arn.ConnectorProfileArn"
    ]
    """<p> The Amazon Resource Name (ARN) of the connector profile. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateConnectorProfileResponse:
    out: UpdateConnectorProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("connectorProfileArn") is not None:
        out["connector_profile_arn"] = data["connectorProfileArn"]
    return out
