"""Generated from Smithy shape ``com.amazonaws.timestreaminfluxdb#RebootDbInstanceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_timestream_influxdb.types.db_instance_identifier


class RebootDbInstanceInput(TypedDict, closed=True):
    identifier: (
        "capo_timestream_influxdb.types.db_instance_identifier.DbInstanceIdentifier"
    )
    """<p>The id of the DB instance to reboot.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RebootDbInstanceInput) -> dict:
    out: dict = {}
    out["identifier"] = value["identifier"]
    return out
