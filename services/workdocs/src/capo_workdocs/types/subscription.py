"""Generated from Smithy shape ``com.amazonaws.workdocs#Subscription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.id_type
    import capo_workdocs.types.subscription_end_point_type
    import capo_workdocs.types.subscription_protocol_type


class Subscription(TypedDict, closed=True):
    subscription_id: NotRequired["capo_workdocs.types.id_type.IdType"]
    """<p>The ID of the subscription.</p>"""
    end_point: NotRequired[
        "capo_workdocs.types.subscription_end_point_type.SubscriptionEndPointType"
    ]
    """<p>The endpoint of the subscription.</p>"""
    protocol: NotRequired[
        "capo_workdocs.types.subscription_protocol_type.SubscriptionProtocolType"
    ]
    """<p>The protocol of the subscription.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Subscription:
    out: Subscription = {}  # type: ignore[typeddict-item]
    if data.get("SubscriptionId") is not None:
        out["subscription_id"] = data["SubscriptionId"]
    if data.get("EndPoint") is not None:
        out["end_point"] = data["EndPoint"]
    if data.get("Protocol") is not None:
        import capo_workdocs.types.subscription_protocol_type

        out["protocol"] = (
            capo_workdocs.types.subscription_protocol_type._deserialize_json(
                data["Protocol"]
            )
        )
    return out
