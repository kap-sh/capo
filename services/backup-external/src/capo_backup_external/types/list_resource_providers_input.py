"""Generated from Smithy shape ``com.amazonaws.backupexternal#ListResourceProvidersInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_arn
    import capo_backup_external.types.next_token
    import capo_backup_external.types.resource_provider_type


class ListResourceProvidersInput(TypedDict, closed=True):
    appliance_arn: NotRequired["capo_backup_external.types.appliance_arn.ApplianceArn"]
    """The Amazon Resource Name (ARN) of the appliance by which to filter the results."""
    max_results: NotRequired["int"]
    """The maximum number of results to return in a single response."""
    next_token: NotRequired["capo_backup_external.types.next_token.NextToken"]
    """The token returned by a previous call to retrieve the next page of results."""
    resource_provider_type: NotRequired[
        "capo_backup_external.types.resource_provider_type.ResourceProviderType"
    ]
    """The resource provider type by which to filter the results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListResourceProvidersInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListResourceProvidersInput:
    out: ListResourceProvidersInput = {}  # type: ignore[typeddict-item]
    if data.get("ApplianceArn") is not None:
        out["appliance_arn"] = data["ApplianceArn"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ResourceProviderType") is not None:
        import capo_backup_external.types.resource_provider_type

        out["resource_provider_type"] = (
            capo_backup_external.types.resource_provider_type.deserialize_json(
                data["ResourceProviderType"]
            )
        )
    return out
