"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchEnableStandardsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.standards_subscriptions


class BatchEnableStandardsResponse(TypedDict, closed=True):
    standards_subscriptions: NotRequired[
        "capo_securityhub.types.standards_subscriptions.StandardsSubscriptions"
    ]
    """<p>The details of the standards subscriptions that were enabled.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchEnableStandardsResponse:
    out: BatchEnableStandardsResponse = {}  # type: ignore[typeddict-item]
    if data.get("StandardsSubscriptions") is not None:
        import capo_securityhub.types.standards_subscriptions

        out["standards_subscriptions"] = (
            capo_securityhub.types.standards_subscriptions._deserialize_json(
                data["StandardsSubscriptions"]
            )
        )
    return out
