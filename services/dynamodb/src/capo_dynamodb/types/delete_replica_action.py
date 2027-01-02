"""Generated from Smithy shape ``com.amazonaws.dynamodb#DeleteReplicaAction``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.region_name


class DeleteReplicaAction(TypedDict, closed=True):
    region_name: "capo_dynamodb.types.region_name.RegionName"
    """<p>The Region of the replica to be removed.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteReplicaAction) -> dict:
    out: dict = {}
    out["RegionName"] = value["region_name"]
    return out
