"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#OutputHeaderConfiguration``."""

from typing_extensions import NotRequired, TypedDict


class OutputHeaderConfiguration(TypedDict, closed=True):
    publish_mqcs: NotRequired["bool"]
    """<p>When true, AWS Elemental MediaPackage includes the MQCS in responses to the CDN. This setting is valid only when <code>InputType</code> is <code>CMAF</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OutputHeaderConfiguration) -> dict:
    out: dict = {}
    if "publish_mqcs" in value:
        out["PublishMQCS"] = value["publish_mqcs"]
    return out


def _deserialize_json(data: dict) -> OutputHeaderConfiguration:
    out: OutputHeaderConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("PublishMQCS") is not None:
        out["publish_mqcs"] = data["PublishMQCS"]
    return out
