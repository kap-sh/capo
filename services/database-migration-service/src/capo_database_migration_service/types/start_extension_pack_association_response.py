"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#StartExtensionPackAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.string


class StartExtensionPackAssociationResponse(TypedDict, closed=True):
    request_identifier: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The identifier for the installation request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartExtensionPackAssociationResponse:
    out: StartExtensionPackAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestIdentifier") is not None:
        out["request_identifier"] = data["RequestIdentifier"]
    return out
