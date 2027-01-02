"""Generated from Smithy shape ``com.amazonaws.ssmincidents#GetReplicationSetInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm_incidents.types.arn


class GetReplicationSetInput(TypedDict, closed=True):
    arn: "capo_ssm_incidents.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the replication set you want to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetReplicationSetInput) -> dict:
    out: dict = {}
    return out
