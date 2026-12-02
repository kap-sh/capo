"""Generated from Smithy shape ``com.amazonaws.context#ConnectionFailure``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.connection_failure_code
    import capo_context.types.failure_message


class ConnectionFailure(TypedDict, closed=True):
    code: "capo_context.types.connection_failure_code.ConnectionFailureCode"
    """<p>A code that identifies why the connection failed. Codes include the following:</p> <ul> <li> <p> <code>GLUE_CONNECTION_UNAVAILABLE</code> - The AWS Glue connection failed AWS Glue validation or no longer exists, or AWS Context couldn't provision catalog synchronization. Check the AWS Glue connection in the AWS Glue console, and then create the connection again.</p> </li> </ul> <p>New codes can be added, so handle a code that you don't recognize. Use <code>code</code>, not <code>message</code>, to decide how to respond.</p>"""
    message: "capo_context.types.failure_message.FailureMessage"
    """<p>The failure message. For an AWS Glue connection that failed validation, this is the StatusReason from AWS Glue. Otherwise, it is a message from AWS Context.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ConnectionFailure) -> dict:
    out: dict = {}
    import capo_context.types.connection_failure_code

    out["code"] = capo_context.types.connection_failure_code.serialize_cbor(
        value["code"]
    )
    out["message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> ConnectionFailure:
    out: ConnectionFailure = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        import capo_context.types.connection_failure_code

        out["code"] = capo_context.types.connection_failure_code.deserialize_cbor(
            data["code"]
        )
    else:
        import typing

        out["code"] = typing.cast(
            "capo_context.types.connection_failure_code.ConnectionFailureCode", ""
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out
