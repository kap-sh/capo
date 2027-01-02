"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#WebhookDeduplicationType``."""

from typing import Literal, TypeAlias, cast

"""<p>How duplicate events are detected. Deduplicating by a caller-supplied ID is not available for a webhook EventSource, because its sender calls an HTTP endpoint and so cannot set an ID per event.</p>"""
WebhookDeduplicationType: TypeAlias = Literal["CONTENT_BASED",]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WebhookDeduplicationType) -> str:
    return value


def _deserialize_cbor(data: str) -> WebhookDeduplicationType:
    return cast(WebhookDeduplicationType, data)
