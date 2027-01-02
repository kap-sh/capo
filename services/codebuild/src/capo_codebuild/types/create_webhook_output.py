"""Generated from Smithy shape ``com.amazonaws.codebuild#CreateWebhookOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.webhook


class CreateWebhookOutput(TypedDict, closed=True):
    webhook: NotRequired["capo_codebuild.types.webhook.Webhook"]
    """<p>Information about a webhook that connects repository events to a build project in CodeBuild.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateWebhookOutput:
    out: CreateWebhookOutput = {}  # type: ignore[typeddict-item]
    if data.get("webhook") is not None:
        import capo_codebuild.types.webhook

        out["webhook"] = capo_codebuild.types.webhook._deserialize_aws_json_1_1(
            data["webhook"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateWebhookOutput:
    out: CreateWebhookOutput = {}  # type: ignore[typeddict-item]
    if data.get("webhook") is not None:
        import capo_codebuild.types.webhook

        out["webhook"] = capo_codebuild.types.webhook._deserialize_cbor(data["webhook"])
    return out
