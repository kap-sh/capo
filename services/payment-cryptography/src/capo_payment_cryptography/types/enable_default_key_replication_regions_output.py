"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#EnableDefaultKeyReplicationRegionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography.types.regions


class EnableDefaultKeyReplicationRegionsOutput(TypedDict, closed=True):
    enabled_replication_regions: "capo_payment_cryptography.types.regions.Regions"
    """<p>The complete list of regions where default key replication is now enabled for the account.</p> <p>This includes both previously enabled regions and the newly added regions from this operation.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> EnableDefaultKeyReplicationRegionsOutput:
    out: EnableDefaultKeyReplicationRegionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("EnabledReplicationRegions") is not None:
        import capo_payment_cryptography.types.regions

        out["enabled_replication_regions"] = (
            capo_payment_cryptography.types.regions._deserialize_aws_json_1_0(
                data["EnabledReplicationRegions"]
            )
        )
    else:
        out["enabled_replication_regions"] = []
    return out
