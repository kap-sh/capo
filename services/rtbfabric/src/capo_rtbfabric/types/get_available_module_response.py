"""Generated from Smithy shape ``com.amazonaws.rtbfabric#GetAvailableModuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_rtbfabric.types.module_arn
    import capo_rtbfabric.types.module_description
    import capo_rtbfabric.types.module_id
    import capo_rtbfabric.types.module_name
    import capo_rtbfabric.types.subscription_status
    import capo_rtbfabric.types.subscription_type


class GetAvailableModuleResponse(TypedDict, closed=True):
    module_id: "capo_rtbfabric.types.module_id.ModuleId"
    """<p>The module's ID.</p>"""
    module_arn: "capo_rtbfabric.types.module_arn.ModuleArn"
    """<p>The module's ARN.</p>"""
    module_name: "capo_rtbfabric.types.module_name.ModuleName"
    """<p>A label, not unique: modules can share a name.</p>"""
    description: NotRequired[
        "capo_rtbfabric.types.module_description.ModuleDescription"
    ]
    """<p>The module's description.</p>"""
    subscription_type: "capo_rtbfabric.types.subscription_type.SubscriptionType"
    """<p>The type of access that you have to the module.</p>"""
    subscription_status: "capo_rtbfabric.types.subscription_status.SubscriptionStatus"
    """<p>Specifies whether your access to the module is current.</p>"""
    marketplace_product_id: NotRequired["str"]
    """<p>The Marketplace product the module is sold under. Present only when subscriptionType is MARKETPLACE.</p>"""
    created_at: "datetime.datetime"
    """<p>The time when the module was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAvailableModuleResponse:
    out: GetAvailableModuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("moduleId") is not None:
        out["module_id"] = data["moduleId"]
    else:
        out["module_id"] = ""
    if data.get("moduleArn") is not None:
        out["module_arn"] = data["moduleArn"]
    else:
        out["module_arn"] = ""
    if data.get("moduleName") is not None:
        out["module_name"] = data["moduleName"]
    else:
        out["module_name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("subscriptionType") is not None:
        import capo_rtbfabric.types.subscription_type

        out["subscription_type"] = (
            capo_rtbfabric.types.subscription_type._deserialize_json(
                data["subscriptionType"]
            )
        )
    else:
        import typing

        out["subscription_type"] = typing.cast(
            "capo_rtbfabric.types.subscription_type.SubscriptionType", ""
        )
    if data.get("subscriptionStatus") is not None:
        import capo_rtbfabric.types.subscription_status

        out["subscription_status"] = (
            capo_rtbfabric.types.subscription_status._deserialize_json(
                data["subscriptionStatus"]
            )
        )
    else:
        import typing

        out["subscription_status"] = typing.cast(
            "capo_rtbfabric.types.subscription_status.SubscriptionStatus", ""
        )
    if data.get("marketplaceProductId") is not None:
        out["marketplace_product_id"] = data["marketplaceProductId"]
    if data.get("createdAt") is not None:
        import capo_rtbfabric.types._prelude.timestamp

        out["created_at"] = capo_rtbfabric.types._prelude.timestamp._deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
