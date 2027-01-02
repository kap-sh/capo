"""Generated from Smithy shape ``com.amazonaws.odb#GetAutonomousDatabaseWalletDetailsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_odb.errors import DeserializationError

if TYPE_CHECKING:
    import capo_odb.types.autonomous_database_wallet_details


class GetAutonomousDatabaseWalletDetailsOutput(TypedDict, closed=True):
    autonomous_database_wallet_details: "capo_odb.types.autonomous_database_wallet_details.AutonomousDatabaseWalletDetails"
    """<p>The wallet details for the Autonomous Database.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetAutonomousDatabaseWalletDetailsOutput:
    out: GetAutonomousDatabaseWalletDetailsOutput = {}  # type: ignore[typeddict-item]
    if data.get("autonomousDatabaseWalletDetails") is not None:
        import capo_odb.types.autonomous_database_wallet_details

        out["autonomous_database_wallet_details"] = (
            capo_odb.types.autonomous_database_wallet_details._deserialize_aws_json_1_0(
                data["autonomousDatabaseWalletDetails"]
            )
        )
    else:
        raise DeserializationError(
            "GetAutonomousDatabaseWalletDetailsOutput.autonomous_database_wallet_details required"
        )
    return out
