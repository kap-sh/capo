"""Generated from Smithy shape ``com.amazonaws.ssmincidents#FindingSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_ssm_incidents.types.finding_id


class FindingSummary(TypedDict, closed=True):
    id: "capo_ssm_incidents.types.finding_id.FindingId"
    """<p>The ID of the finding.</p>"""
    last_modified_time: "datetime.datetime"
    """<p>The timestamp for when the finding was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FindingSummary:
    out: FindingSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("lastModifiedTime") is not None:
        import capo_ssm_incidents.types._prelude.timestamp

        out["last_modified_time"] = (
            capo_ssm_incidents.types._prelude.timestamp._deserialize_json(
                data["lastModifiedTime"]
            )
        )
    else:
        import datetime

        out["last_modified_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
