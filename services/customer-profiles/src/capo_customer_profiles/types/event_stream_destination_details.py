"""Generated from Smithy shape ``com.amazonaws.customerprofiles#EventStreamDestinationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.event_stream_destination_status
    import capo_customer_profiles.types.string1_to255
    import capo_customer_profiles.types.string1_to1000
    import capo_customer_profiles.types.timestamp


class EventStreamDestinationDetails(TypedDict, closed=True):
    uri: "capo_customer_profiles.types.string1_to255.string1To255"
    """<p>The StreamARN of the destination to deliver profile events to. For example, arn:aws:kinesis:region:account-id:stream/stream-name.</p>"""
    status: "capo_customer_profiles.types.event_stream_destination_status.EventStreamDestinationStatus"
    """<p>The status of enabling the Kinesis stream as a destination for export.</p>"""
    unhealthy_since: NotRequired["capo_customer_profiles.types.timestamp.timestamp"]
    """<p>The timestamp when the status last changed to <code>UNHEALHY</code>.</p>"""
    message: NotRequired["capo_customer_profiles.types.string1_to1000.string1To1000"]
    """<p>The human-readable string that corresponds to the error or success while enabling the streaming destination.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EventStreamDestinationDetails:
    out: EventStreamDestinationDetails = {}  # type: ignore[typeddict-item]
    if data.get("Uri") is not None:
        out["uri"] = data["Uri"]
    else:
        out["uri"] = ""
    if data.get("Status") is not None:
        import capo_customer_profiles.types.event_stream_destination_status

        out["status"] = (
            capo_customer_profiles.types.event_stream_destination_status._deserialize_json(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_customer_profiles.types.event_stream_destination_status.EventStreamDestinationStatus",
            "",
        )
    if data.get("UnhealthySince") is not None:
        import capo_customer_profiles.types.timestamp

        out["unhealthy_since"] = (
            capo_customer_profiles.types.timestamp._deserialize_json(
                data["UnhealthySince"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
