"""Generated from Smithy shape ``com.amazonaws.appintegrations#ApplicationAssociationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.arn
    import capo_appintegrations.types.client_id


class ApplicationAssociationSummary(TypedDict, closed=True):
    application_association_arn: NotRequired["capo_appintegrations.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the Application Association.</p>"""
    application_arn: NotRequired["capo_appintegrations.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the Application.</p>"""
    client_id: NotRequired["capo_appintegrations.types.client_id.ClientId"]
    """<p>The identifier for the client that is associated with the Application Association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApplicationAssociationSummary:
    out: ApplicationAssociationSummary = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationAssociationArn") is not None:
        out["application_association_arn"] = data["ApplicationAssociationArn"]
    if data.get("ApplicationArn") is not None:
        out["application_arn"] = data["ApplicationArn"]
    if data.get("ClientId") is not None:
        out["client_id"] = data["ClientId"]
    return out
