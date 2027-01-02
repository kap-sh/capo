"""Generated from Smithy shape ``com.amazonaws.appintegrations#CreateDataIntegrationAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.arn
    import capo_appintegrations.types.uuid


class CreateDataIntegrationAssociationResponse(TypedDict, closed=True):
    data_integration_association_id: NotRequired["capo_appintegrations.types.uuid.UUID"]
    """<p>A unique identifier. for the DataIntegrationAssociation.</p>"""
    data_integration_arn: NotRequired["capo_appintegrations.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) for the DataIntegration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateDataIntegrationAssociationResponse:
    out: CreateDataIntegrationAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("DataIntegrationAssociationId") is not None:
        out["data_integration_association_id"] = data["DataIntegrationAssociationId"]
    if data.get("DataIntegrationArn") is not None:
        out["data_integration_arn"] = data["DataIntegrationArn"]
    return out
