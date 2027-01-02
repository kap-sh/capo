"""Generated from Smithy shape ``com.amazonaws.codepipeline#WebhookFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.webhook_filter_rule

WebhookFilters: TypeAlias = list[
    "capo_codepipeline.types.webhook_filter_rule.WebhookFilterRule"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WebhookFilters) -> list:
    import capo_codepipeline.types.webhook_filter_rule

    out: list = []
    for item in value:
        out.append(
            capo_codepipeline.types.webhook_filter_rule._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> WebhookFilters:
    import capo_codepipeline.types.webhook_filter_rule

    out: WebhookFilters = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codepipeline.types.webhook_filter_rule._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WebhookFilters) -> list:
    import capo_codepipeline.types.webhook_filter_rule

    out: list = []
    for item in value:
        out.append(capo_codepipeline.types.webhook_filter_rule._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> WebhookFilters:
    import capo_codepipeline.types.webhook_filter_rule

    out: WebhookFilters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codepipeline.types.webhook_filter_rule._deserialize_cbor(item))
    return out
