"""Generated from Smithy shape ``com.amazonaws.securitylake#UpdateSubscriberResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.subscriber_resource


class UpdateSubscriberResponse(TypedDict, closed=True):
    subscriber: NotRequired[
        "capo_securitylake.types.subscriber_resource.SubscriberResource"
    ]
    """<p>The updated subscriber information.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateSubscriberResponse:
    out: UpdateSubscriberResponse = {}  # type: ignore[typeddict-item]
    if data.get("subscriber") is not None:
        import capo_securitylake.types.subscriber_resource

        out["subscriber"] = (
            capo_securitylake.types.subscriber_resource._deserialize_json(
                data["subscriber"]
            )
        )
    return out
