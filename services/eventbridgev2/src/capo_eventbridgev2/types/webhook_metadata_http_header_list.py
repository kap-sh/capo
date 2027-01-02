"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#WebhookMetadataHttpHeaderList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eventbridgev2.types.webhook_metadata_http_header_name

WebhookMetadataHttpHeaderList: TypeAlias = list[
    "capo_eventbridgev2.types.webhook_metadata_http_header_name.WebhookMetadataHttpHeaderName"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WebhookMetadataHttpHeaderList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> WebhookMetadataHttpHeaderList:
    return [item for item in data if item is not None]
