"""Generated from Smithy shape ``com.amazonaws.medialive#ListCloudWatchAlarmTemplatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.max_results


class ListCloudWatchAlarmTemplatesRequest(TypedDict, closed=True):
    group_identifier: NotRequired["capo_medialive.types.__string.__string"]
    """A cloudwatch alarm template group's identifier. Can be either be its id or current name."""
    max_results: NotRequired["capo_medialive.types.max_results.MaxResults"]
    next_token: NotRequired["capo_medialive.types.__string.__string"]
    """A token used to retrieve the next set of results in paginated list responses."""
    scope: NotRequired["capo_medialive.types.__string.__string"]
    """Represents the scope of a resource, with options for all scopes, AWS provided resources, or local resources."""
    signal_map_identifier: NotRequired["capo_medialive.types.__string.__string"]
    """A signal map's identifier. Can be either be its id or current name."""


# --- restJson1 ser/de ---
def serialize_json(value: ListCloudWatchAlarmTemplatesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListCloudWatchAlarmTemplatesRequest:
    out: ListCloudWatchAlarmTemplatesRequest = {}  # type: ignore[typeddict-item]
    if data.get("GroupIdentifier") is not None:
        out["group_identifier"] = data["GroupIdentifier"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Scope") is not None:
        out["scope"] = data["Scope"]
    if data.get("SignalMapIdentifier") is not None:
        out["signal_map_identifier"] = data["SignalMapIdentifier"]
    return out
