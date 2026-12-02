"""Generated from Smithy shape ``com.amazonaws.s3tables#GetChannelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.channel_error_code
    import capo_s3tables.types.channel_state


class GetChannelResponse(TypedDict, closed=True):
    state: "capo_s3tables.types.channel_state.ChannelState"
    """<p>The current state of the channel. The state is one of the following values:</p> <ul> <li> <p> <code>active</code> – The channel is operating normally.</p> </li> <li> <p> <code>failing</code> – The channel can't commit rows to the table because of an error that requires your action. For details, see <code>errorCode</code> and <code>errorMessage</code>.</p> </li> </ul>"""
    approximate_number_of_buffered_rows: "int"
    """<p>The approximate number of rows that the channel has buffered and not yet committed to the table.</p>"""
    error_code: NotRequired["capo_s3tables.types.channel_error_code.ChannelErrorCode"]
    """<p>The code of the error that's blocking the channel from committing buffered rows to the table. For how to fix each error, see <code>ChannelErrorCode</code>. <code>GetChannel</code> returns this value only when <code>state</code> is <code>failing</code>.</p>"""
    error_message: NotRequired["str"]
    """<p>A message that describes the error in <code>errorCode</code>. <code>GetChannel</code> returns this value only together with <code>errorCode</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetChannelResponse) -> dict:
    out: dict = {}
    import capo_s3tables.types.channel_state

    out["state"] = capo_s3tables.types.channel_state.serialize_json(value["state"])
    out["approximateNumberOfBufferedRows"] = value[
        "approximate_number_of_buffered_rows"
    ]
    if "error_code" in value:
        import capo_s3tables.types.channel_error_code

        out["errorCode"] = capo_s3tables.types.channel_error_code.serialize_json(
            value["error_code"]
        )
    if "error_message" in value:
        out["errorMessage"] = value["error_message"]
    return out


def deserialize_json(data: dict) -> GetChannelResponse:
    out: GetChannelResponse = {}  # type: ignore[typeddict-item]
    if data.get("state") is not None:
        import capo_s3tables.types.channel_state

        out["state"] = capo_s3tables.types.channel_state.deserialize_json(data["state"])
    else:
        import typing

        out["state"] = typing.cast("capo_s3tables.types.channel_state.ChannelState", "")
    if data.get("approximateNumberOfBufferedRows") is not None:
        out["approximate_number_of_buffered_rows"] = data[
            "approximateNumberOfBufferedRows"
        ]
    else:
        out["approximate_number_of_buffered_rows"] = 0
    if data.get("errorCode") is not None:
        import capo_s3tables.types.channel_error_code

        out["error_code"] = capo_s3tables.types.channel_error_code.deserialize_json(
            data["errorCode"]
        )
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
