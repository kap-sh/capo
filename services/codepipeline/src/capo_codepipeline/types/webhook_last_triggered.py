"""Generated from Smithy shape ``com.amazonaws.codepipeline#WebhookLastTriggered``."""

import datetime
from typing import TypeAlias

WebhookLastTriggered: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> WebhookLastTriggered:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: WebhookLastTriggered) -> WebhookLastTriggered:
    return data
