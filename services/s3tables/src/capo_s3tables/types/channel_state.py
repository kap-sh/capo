"""Generated from Smithy shape ``com.amazonaws.s3tables#ChannelState``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies the state of a channel. <code>GetChannel</code> returns one of the following values:</p> <ul> <li> <p> <code>active</code> – The channel is operating normally.</p> </li> <li> <p> <code>failing</code> – The channel can't commit rows to the table because of an error that requires your action. For details, see <code>errorCode</code> and <code>errorMessage</code> in the <code>GetChannel</code> response.</p> </li> </ul>"""
ChannelState: TypeAlias = Literal[
    "active",
    "failing",
]


# --- restJson1 ser/de ---
def serialize_json(value: ChannelState) -> str:
    return value


def deserialize_json(data: str) -> ChannelState:
    return cast(ChannelState, data)
