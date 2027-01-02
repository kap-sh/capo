"""Generated from Smithy shape ``com.amazonaws.drs#ReverseReplicationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.source_server_arn


class ReverseReplicationResponse(TypedDict, closed=True):
    reversed_direction_source_server_arn: NotRequired[
        "capo_drs.types.source_server_arn.SourceServerARN"
    ]
    """<p>ARN of created SourceServer.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReverseReplicationResponse:
    out: ReverseReplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("reversedDirectionSourceServerArn") is not None:
        out["reversed_direction_source_server_arn"] = data[
            "reversedDirectionSourceServerArn"
        ]
    return out
