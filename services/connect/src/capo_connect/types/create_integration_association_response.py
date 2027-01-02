"""Generated from Smithy shape ``com.amazonaws.connect#CreateIntegrationAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.integration_association_id


class CreateIntegrationAssociationResponse(TypedDict, closed=True):
    integration_association_id: NotRequired[
        "capo_connect.types.integration_association_id.IntegrationAssociationId"
    ]
    """<p>The identifier for the integration association.</p>"""
    integration_association_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) for the association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateIntegrationAssociationResponse:
    out: CreateIntegrationAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("IntegrationAssociationId") is not None:
        out["integration_association_id"] = data["IntegrationAssociationId"]
    if data.get("IntegrationAssociationArn") is not None:
        out["integration_association_arn"] = data["IntegrationAssociationArn"]
    return out
