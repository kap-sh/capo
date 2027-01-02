"""Generated from Smithy shape ``com.amazonaws.codepipeline#WebhookList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.list_webhook_item

WebhookList: TypeAlias = list[
    "capo_codepipeline.types.list_webhook_item.ListWebhookItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> WebhookList:
    import capo_codepipeline.types.list_webhook_item

    out: WebhookList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codepipeline.types.list_webhook_item._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> WebhookList:
    import capo_codepipeline.types.list_webhook_item

    out: WebhookList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codepipeline.types.list_webhook_item._deserialize_cbor(item))
    return out
