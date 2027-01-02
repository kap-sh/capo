"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#SyncResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.application_arn
    import capo_service_catalog_appregistry.types.arn
    import capo_service_catalog_appregistry.types.sync_action


class SyncResourceResponse(TypedDict, closed=True):
    application_arn: NotRequired[
        "capo_service_catalog_appregistry.types.application_arn.ApplicationArn"
    ]
    """<p>The Amazon resource name (ARN) that specifies the application.</p>"""
    resource_arn: NotRequired["capo_service_catalog_appregistry.types.arn.Arn"]
    """<p>The Amazon resource name (ARN) that specifies the resource.</p>"""
    action_taken: NotRequired[
        "capo_service_catalog_appregistry.types.sync_action.SyncAction"
    ]
    """<p>The results of the output if an application is associated with an ARN value, which could be <code>syncStarted</code> or None.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SyncResourceResponse:
    out: SyncResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("applicationArn") is not None:
        out["application_arn"] = data["applicationArn"]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    if data.get("actionTaken") is not None:
        import capo_service_catalog_appregistry.types.sync_action

        out["action_taken"] = (
            capo_service_catalog_appregistry.types.sync_action._deserialize_json(
                data["actionTaken"]
            )
        )
    return out
