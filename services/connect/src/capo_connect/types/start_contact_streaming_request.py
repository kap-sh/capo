"""Generated from Smithy shape ``com.amazonaws.connect#StartContactStreamingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.chat_streaming_configuration
    import capo_connect.types.client_token
    import capo_connect.types.contact_id
    import capo_connect.types.instance_id


class StartContactStreamingRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    contact_id: "capo_connect.types.contact_id.ContactId"
    """<p>The identifier of the contact. This is the identifier of the contact associated with the first interaction with the contact center.</p>"""
    chat_streaming_configuration: (
        "capo_connect.types.chat_streaming_configuration.ChatStreamingConfiguration"
    )
    """<p>The streaming configuration, such as the Amazon SNS streaming endpoint.</p>"""
    client_token: "capo_connect.types.client_token.ClientToken"
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided, the Amazon Web Services SDK populates this field. For more information about idempotency, see <a href="https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/">Making retries safe with idempotent APIs</a>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartContactStreamingRequest) -> dict:
    out: dict = {}
    out["InstanceId"] = value["instance_id"]
    out["ContactId"] = value["contact_id"]
    import capo_connect.types.chat_streaming_configuration

    out["ChatStreamingConfiguration"] = (
        capo_connect.types.chat_streaming_configuration._serialize_json(
            value["chat_streaming_configuration"]
        )
    )
    out["ClientToken"] = value["client_token"]
    return out
