"""Generated from Smithy shape ``com.amazonaws.odb#AutonomousDatabaseWalletDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_odb.types.autonomous_database_wallet_status
    import capo_odb.types.wallet_password_source_summary


class AutonomousDatabaseWalletDetails(TypedDict, closed=True):
    status: NotRequired[
        "capo_odb.types.autonomous_database_wallet_status.AutonomousDatabaseWalletStatus"
    ]
    """<p>The current status of the Autonomous Database wallet.</p>"""
    time_rotated: NotRequired["datetime.datetime"]
    """<p>The date and time when the Autonomous Database wallet was last rotated.</p>"""
    password_source_summary: NotRequired[
        "capo_odb.types.wallet_password_source_summary.WalletPasswordSourceSummary"
    ]
    """<p>The summary of the password source configuration for the Autonomous Database wallet.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AutonomousDatabaseWalletDetails:
    out: AutonomousDatabaseWalletDetails = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_odb.types.autonomous_database_wallet_status

        out["status"] = (
            capo_odb.types.autonomous_database_wallet_status._deserialize_aws_json_1_0(
                data["status"]
            )
        )
    if data.get("timeRotated") is not None:
        import datetime

        out["time_rotated"] = datetime.datetime.fromisoformat(
            data["timeRotated"].replace("Z", "+00:00")
        )
    if data.get("passwordSourceSummary") is not None:
        import capo_odb.types.wallet_password_source_summary

        out["password_source_summary"] = (
            capo_odb.types.wallet_password_source_summary._deserialize_aws_json_1_0(
                data["passwordSourceSummary"]
            )
        )
    return out
