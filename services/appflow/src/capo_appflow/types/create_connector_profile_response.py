"""Generated from Smithy shape ``com.amazonaws.appflow#CreateConnectorProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.connector_profile_arn


class CreateConnectorProfileResponse(TypedDict, closed=True):
    connector_profile_arn: NotRequired[
        "capo_appflow.types.connector_profile_arn.ConnectorProfileArn"
    ]
    """<p> The Amazon Resource Name (ARN) of the connector profile. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateConnectorProfileResponse:
    out: CreateConnectorProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("connectorProfileArn") is not None:
        out["connector_profile_arn"] = data["connectorProfileArn"]
    return out
