"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ResoldUnifiedOperations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.account_id
    import capo_partnercentral_channel.types.coverage


class ResoldUnifiedOperations(TypedDict, closed=True):
    coverage: "capo_partnercentral_channel.types.coverage.Coverage"
    """<p>The coverage level for resold unified operations support.</p>"""
    tam_location: "str"
    """<p>The location of the Technical Account Manager (TAM).</p>"""
    charge_account_id: NotRequired[
        "capo_partnercentral_channel.types.account_id.AccountId"
    ]
    """<p>The AWS account ID to charge for the support plan.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ResoldUnifiedOperations) -> dict:
    out: dict = {}
    import capo_partnercentral_channel.types.coverage

    out["coverage"] = (
        capo_partnercentral_channel.types.coverage._serialize_aws_json_1_0(
            value["coverage"]
        )
    )
    out["tamLocation"] = value["tam_location"]
    if "charge_account_id" in value:
        out["chargeAccountId"] = value["charge_account_id"]
    return out
