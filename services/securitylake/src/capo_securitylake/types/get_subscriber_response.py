"""Generated from Smithy shape ``com.amazonaws.securitylake#GetSubscriberResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.subscriber_resource


class GetSubscriberResponse(TypedDict, closed=True):
    subscriber: NotRequired[
        "capo_securitylake.types.subscriber_resource.SubscriberResource"
    ]
    """<p>The subscriber information for the specified subscriber ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSubscriberResponse:
    out: GetSubscriberResponse = {}  # type: ignore[typeddict-item]
    if data.get("subscriber") is not None:
        import capo_securitylake.types.subscriber_resource

        out["subscriber"] = (
            capo_securitylake.types.subscriber_resource._deserialize_json(
                data["subscriber"]
            )
        )
    return out
