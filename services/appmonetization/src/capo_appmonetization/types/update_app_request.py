"""Generated from Smithy shape ``com.amazonaws.appmonetization#UpdateAppRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_description
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.app_name
    import capo_appmonetization.types.cost_tracking_configuration
    import capo_appmonetization.types.request_scope
    import capo_appmonetization.types.resource_arn


class UpdateAppRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app to update. You can identify the app by either its ID or its Amazon Resource Name (ARN). If you provide both, they must refer to the same app."""
    name: NotRequired["capo_appmonetization.types.app_name.AppName"]
    """A human-readable display name for the app."""
    description: NotRequired[
        "capo_appmonetization.types.app_description.AppDescription"
    ]
    """The new description. An empty string clears it; omitting the member keeps the current one."""
    identifier: NotRequired["capo_appmonetization.types.resource_arn.ResourceArn"]
    """The Amazon Resource Name (ARN) of the app. You can identify the app by either its ID or its ARN. If you provide both, they must refer to the same app. A sandbox ARN names the app's sandbox; if you also send scope, the two must name the same environment."""
    scope: NotRequired["capo_appmonetization.types.request_scope.RequestScope"]
    """The environment to act on: live or sandbox. Optional. You can name the environment with this member, with a sandbox resource ARN, or both; if you send both they must name the same environment, or the request is rejected."""
    cost_tracking: NotRequired[
        "capo_appmonetization.types.cost_tracking_configuration.CostTrackingConfiguration"
    ]
    """Optional cost-tracking configuration: the IAM role AWS App Monetization uses to track this app's AWS costs. Passing a role also requires permission for iam:PassRole on it. You can send it with or without a new name or description."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateAppRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "cost_tracking" in value:
        import capo_appmonetization.types.cost_tracking_configuration

        out["costTracking"] = (
            capo_appmonetization.types.cost_tracking_configuration.serialize_json(
                value["cost_tracking"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateAppRequest:
    out: UpdateAppRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("scope") is not None:
        import capo_appmonetization.types.request_scope

        out["scope"] = capo_appmonetization.types.request_scope.deserialize_json(
            data["scope"]
        )
    if data.get("costTracking") is not None:
        import capo_appmonetization.types.cost_tracking_configuration

        out["cost_tracking"] = (
            capo_appmonetization.types.cost_tracking_configuration.deserialize_json(
                data["costTracking"]
            )
        )
    return out
