"""Generated from Smithy shape ``com.amazonaws.marketplacecommerceanalytics#GenerateDataSetResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_commerce_analytics.types.data_set_request_id


class GenerateDataSetResult(TypedDict, closed=True):
    data_set_request_id: NotRequired[
        "capo_marketplace_commerce_analytics.types.data_set_request_id.DataSetRequestId"
    ]
    """A unique identifier representing a specific request to the GenerateDataSet operation. This identifier can be used to correlate a request with notifications from the SNS topic."""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GenerateDataSetResult:
    out: GenerateDataSetResult = {}  # type: ignore[typeddict-item]
    if data.get("dataSetRequestId") is not None:
        out["data_set_request_id"] = data["dataSetRequestId"]
    return out
