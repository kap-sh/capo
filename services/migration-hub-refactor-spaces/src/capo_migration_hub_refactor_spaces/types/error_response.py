"""Generated from Smithy shape ``com.amazonaws.migrationhubrefactorspaces#ErrorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migration_hub_refactor_spaces.types.account_id
    import capo_migration_hub_refactor_spaces.types.additional_details
    import capo_migration_hub_refactor_spaces.types.error_code
    import capo_migration_hub_refactor_spaces.types.error_message
    import capo_migration_hub_refactor_spaces.types.error_resource_type
    import capo_migration_hub_refactor_spaces.types.resource_identifier


class ErrorResponse(TypedDict, closed=True):
    code: NotRequired["capo_migration_hub_refactor_spaces.types.error_code.ErrorCode"]
    """<p>The error code associated with the error. </p>"""
    message: NotRequired[
        "capo_migration_hub_refactor_spaces.types.error_message.ErrorMessage"
    ]
    """<p>The message associated with the error. </p>"""
    account_id: NotRequired[
        "capo_migration_hub_refactor_spaces.types.account_id.AccountId"
    ]
    """<p>The Amazon Web Services account ID of the resource owner. </p>"""
    resource_identifier: NotRequired[
        "capo_migration_hub_refactor_spaces.types.resource_identifier.ResourceIdentifier"
    ]
    """<p>The ID of the resource. </p>"""
    resource_type: NotRequired[
        "capo_migration_hub_refactor_spaces.types.error_resource_type.ErrorResourceType"
    ]
    """<p>The type of resource. </p>"""
    additional_details: NotRequired[
        "capo_migration_hub_refactor_spaces.types.additional_details.AdditionalDetails"
    ]
    """<p>Additional details about the error. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorResponse:
    out: ErrorResponse = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("ResourceIdentifier") is not None:
        out["resource_identifier"] = data["ResourceIdentifier"]
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    if data.get("AdditionalDetails") is not None:
        import capo_migration_hub_refactor_spaces.types.additional_details

        out["additional_details"] = (
            capo_migration_hub_refactor_spaces.types.additional_details._deserialize_json(
                data["AdditionalDetails"]
            )
        )
    return out
