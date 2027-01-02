"""Generated from Smithy shape ``com.amazonaws.workdocs#CreateNotificationSubscriptionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.subscription


class CreateNotificationSubscriptionResponse(TypedDict, closed=True):
    subscription: NotRequired["capo_workdocs.types.subscription.Subscription"]
    """<p>The subscription.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateNotificationSubscriptionResponse:
    out: CreateNotificationSubscriptionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Subscription") is not None:
        import capo_workdocs.types.subscription

        out["subscription"] = capo_workdocs.types.subscription._deserialize_json(
            data["Subscription"]
        )
    return out
