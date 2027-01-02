"""Generated from Smithy shape ``com.amazonaws.kafka#DescribeConfigurationRevisionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__blob
    import capo_kafka.types.__long
    import capo_kafka.types.__string
    import capo_kafka.types.__timestamp_iso8601


class DescribeConfigurationRevisionResponse(TypedDict, closed=True):
    arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the configuration.</p>"""
    creation_time: NotRequired[
        "capo_kafka.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The time when the configuration was created.</p>"""
    description: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The description of the configuration.</p>"""
    revision: NotRequired["capo_kafka.types.__long.__long"]
    """<p>The revision number.</p>"""
    server_properties: NotRequired["capo_kafka.types.__blob.__blob"]
    """<p>Contents of the <filename>server.properties</filename> file. When using the API, you must ensure that the contents of the file are base64 encoded. When using the AWS Management Console, the SDK, or the AWS CLI, the contents of <filename>server.properties</filename> can be in plaintext.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeConfigurationRevisionResponse:
    out: DescribeConfigurationRevisionResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("creationTime") is not None:
        import capo_kafka.types.__timestamp_iso8601

        out["creation_time"] = capo_kafka.types.__timestamp_iso8601._deserialize_json(
            data["creationTime"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    if data.get("serverProperties") is not None:
        import capo_kafka.types.__blob

        out["server_properties"] = capo_kafka.types.__blob._deserialize_json(
            data["serverProperties"]
        )
    return out
