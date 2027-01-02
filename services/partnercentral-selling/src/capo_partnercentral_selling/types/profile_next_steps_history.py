"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ProfileNextStepsHistory``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.date_time


class ProfileNextStepsHistory(TypedDict, closed=True):
    value: "str"
    """<p>Represents the details of the next step recorded, such as follow-up actions or decisions made. This field helps in tracking progress and ensuring alignment with project goals.</p>"""
    time: "capo_partnercentral_selling.types.date_time.DateTime"
    """<p>Indicates the date and time when a particular next step was recorded or planned. This helps in managing the timeline for the opportunity.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ProfileNextStepsHistory:
    out: ProfileNextStepsHistory = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    else:
        out["value"] = ""
    if data.get("Time") is not None:
        import capo_partnercentral_selling.types.date_time

        out["time"] = (
            capo_partnercentral_selling.types.date_time._deserialize_aws_json_1_0(
                data["Time"]
            )
        )
    else:
        import datetime

        out["time"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
