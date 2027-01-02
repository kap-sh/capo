"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#DescribeDatasetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.dataset_identifier


class DescribeDatasetRequest(TypedDict, closed=True):
    dataset_name: "capo_lookoutequipment.types.dataset_identifier.DatasetIdentifier"
    """<p>The name of the dataset to be described. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DescribeDatasetRequest) -> dict:
    out: dict = {}
    out["DatasetName"] = value["dataset_name"]
    return out
