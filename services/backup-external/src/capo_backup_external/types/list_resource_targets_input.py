"""Generated from Smithy shape ``com.amazonaws.backupexternal#ListResourceTargetsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.next_token
    import capo_backup_external.types.resource_provider_arn
    import capo_backup_external.types.resource_target_type


class ListResourceTargetsInput(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """The maximum number of results to return in a single response."""
    next_token: NotRequired["capo_backup_external.types.next_token.NextToken"]
    """The token returned by a previous call to retrieve the next page of results."""
    resource_provider_arn: NotRequired[
        "capo_backup_external.types.resource_provider_arn.ResourceProviderArn"
    ]
    """The Amazon Resource Name (ARN) of the resource provider by which to filter the results."""
    resource_target_type: NotRequired[
        "capo_backup_external.types.resource_target_type.ResourceTargetType"
    ]
    """The resource target type by which to filter the results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListResourceTargetsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListResourceTargetsInput:
    out: ListResourceTargetsInput = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ResourceProviderArn") is not None:
        out["resource_provider_arn"] = data["ResourceProviderArn"]
    if data.get("ResourceTargetType") is not None:
        import capo_backup_external.types.resource_target_type

        out["resource_target_type"] = (
            capo_backup_external.types.resource_target_type.deserialize_json(
                data["ResourceTargetType"]
            )
        )
    return out
