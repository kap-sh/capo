"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#WebhookDeduplicationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.webhook_deduplication_type


class WebhookDeduplicationConfiguration(TypedDict, closed=True):
    deduplication_type: (
        "capo_eventbridgev2.types.webhook_deduplication_type.WebhookDeduplicationType"
    )
    """<p>How duplicate events are detected.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WebhookDeduplicationConfiguration) -> dict:
    out: dict = {}
    import capo_eventbridgev2.types.webhook_deduplication_type

    out["DeduplicationType"] = (
        capo_eventbridgev2.types.webhook_deduplication_type._serialize_cbor(
            value["deduplication_type"]
        )
    )
    return out


def _deserialize_cbor(data: dict) -> WebhookDeduplicationConfiguration:
    out: WebhookDeduplicationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("DeduplicationType") is not None:
        import capo_eventbridgev2.types.webhook_deduplication_type

        out["deduplication_type"] = (
            capo_eventbridgev2.types.webhook_deduplication_type._deserialize_cbor(
                data["DeduplicationType"]
            )
        )
    else:
        import typing

        out["deduplication_type"] = typing.cast(
            "capo_eventbridgev2.types.webhook_deduplication_type.WebhookDeduplicationType",
            "",
        )
    return out
