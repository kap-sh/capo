"""Generated from Smithy shape ``com.amazonaws.odb#StartAutonomousDatabaseRefreshInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_odb.types.resource_id_or_arn


class StartAutonomousDatabaseRefreshInput(TypedDict, closed=True):
    autonomous_database_id: "capo_odb.types.resource_id_or_arn.ResourceIdOrArn"
    """<p>The unique identifier of the refreshable clone Autonomous Database to refresh.</p>"""
    time_of_refresh_cutoff: NotRequired["datetime.datetime"]
    """<p>The date and time up to which the refreshable clone Autonomous Database is refreshed from its source database. Data committed on the source database after this time isn't applied to the refreshable clone. The time must be at least 1 minute and at most 7 days in the past, and later than the clone's last refresh point.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: StartAutonomousDatabaseRefreshInput) -> dict:
    out: dict = {}
    out["autonomousDatabaseId"] = value["autonomous_database_id"]
    if "time_of_refresh_cutoff" in value:
        import capo_odb._protocol.serialize

        out["timeOfRefreshCutoff"] = capo_odb._protocol.serialize.fmt_date_time(
            value["time_of_refresh_cutoff"]
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> StartAutonomousDatabaseRefreshInput:
    out: StartAutonomousDatabaseRefreshInput = {}  # type: ignore[typeddict-item]
    if data.get("autonomousDatabaseId") is not None:
        out["autonomous_database_id"] = data["autonomousDatabaseId"]
    else:
        out["autonomous_database_id"] = ""
    if data.get("timeOfRefreshCutoff") is not None:
        import datetime

        out["time_of_refresh_cutoff"] = datetime.datetime.fromisoformat(
            data["timeOfRefreshCutoff"].replace("Z", "+00:00")
        )
    return out
