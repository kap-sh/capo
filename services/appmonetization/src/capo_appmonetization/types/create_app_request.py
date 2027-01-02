"""Generated from Smithy shape ``com.amazonaws.appmonetization#CreateAppRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_description
    import capo_appmonetization.types.app_name
    import capo_appmonetization.types.client_token
    import capo_appmonetization.types.cost_tracking_configuration
    import capo_appmonetization.types.tag_map


class CreateAppRequest(TypedDict, closed=True):
    name: "capo_appmonetization.types.app_name.AppName"
    """A human-readable display name for the app."""
    description: NotRequired[
        "capo_appmonetization.types.app_description.AppDescription"
    ]
    """A longer description of what the app does."""
    client_token: NotRequired["capo_appmonetization.types.client_token.ClientToken"]
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error."""
    tags: NotRequired["capo_appmonetization.types.tag_map.TagMap"]
    """Optional tags to add to the app when it is created. To add tags when you create the app, you must also have permission for appmonetization:TagResource."""
    cost_tracking: NotRequired[
        "capo_appmonetization.types.cost_tracking_configuration.CostTrackingConfiguration"
    ]
    """Optional cost-tracking configuration: the IAM role AWS App Monetization uses to track this app's AWS costs. To pass a role, you must have permission for iam:PassRole on it."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAppRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_appmonetization.types.tag_map

        out["tags"] = capo_appmonetization.types.tag_map._serialize_json(value["tags"])
    if "cost_tracking" in value:
        import capo_appmonetization.types.cost_tracking_configuration

        out["costTracking"] = (
            capo_appmonetization.types.cost_tracking_configuration._serialize_json(
                value["cost_tracking"]
            )
        )
    return out
