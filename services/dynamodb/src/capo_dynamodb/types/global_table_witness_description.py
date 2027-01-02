"""Generated from Smithy shape ``com.amazonaws.dynamodb#GlobalTableWitnessDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.region_name
    import capo_dynamodb.types.witness_status


class GlobalTableWitnessDescription(TypedDict, closed=True):
    region_name: NotRequired["capo_dynamodb.types.region_name.RegionName"]
    """<p>The name of the Amazon Web Services Region that serves as a witness for the MRSC global table.</p>"""
    witness_status: NotRequired["capo_dynamodb.types.witness_status.WitnessStatus"]
    """<p>The current status of the witness Region in the MRSC global table.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GlobalTableWitnessDescription:
    out: GlobalTableWitnessDescription = {}  # type: ignore[typeddict-item]
    if data.get("RegionName") is not None:
        out["region_name"] = data["RegionName"]
    if data.get("WitnessStatus") is not None:
        import capo_dynamodb.types.witness_status

        out["witness_status"] = (
            capo_dynamodb.types.witness_status._deserialize_aws_json_1_0(
                data["WitnessStatus"]
            )
        )
    return out
