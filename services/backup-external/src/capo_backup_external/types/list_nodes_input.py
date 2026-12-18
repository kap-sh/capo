"""Generated from Smithy shape ``com.amazonaws.backupexternal#ListNodesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_arn
    import capo_backup_external.types.next_token


class ListNodesInput(TypedDict, closed=True):
    appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance."""
    max_results: NotRequired["int"]
    """The maximum number of results to return in a single response."""
    next_token: NotRequired["capo_backup_external.types.next_token.NextToken"]
    """The token returned by a previous call to retrieve the next page of results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListNodesInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListNodesInput:
    out: ListNodesInput = {}  # type: ignore[typeddict-item]
    if data.get("ApplianceArn") is not None:
        out["appliance_arn"] = data["ApplianceArn"]
    else:
        out["appliance_arn"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
