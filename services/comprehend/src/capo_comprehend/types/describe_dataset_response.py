"""Generated from Smithy shape ``com.amazonaws.comprehend#DescribeDatasetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.dataset_properties


class DescribeDatasetResponse(TypedDict, closed=True):
    dataset_properties: NotRequired[
        "capo_comprehend.types.dataset_properties.DatasetProperties"
    ]
    """<p>The dataset properties.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDatasetResponse:
    out: DescribeDatasetResponse = {}  # type: ignore[typeddict-item]
    if data.get("DatasetProperties") is not None:
        import capo_comprehend.types.dataset_properties

        out["dataset_properties"] = (
            capo_comprehend.types.dataset_properties._deserialize_aws_json_1_1(
                data["DatasetProperties"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeDatasetResponse:
    out: DescribeDatasetResponse = {}  # type: ignore[typeddict-item]
    if data.get("DatasetProperties") is not None:
        import capo_comprehend.types.dataset_properties

        out["dataset_properties"] = (
            capo_comprehend.types.dataset_properties._deserialize_cbor(
                data["DatasetProperties"]
            )
        )
    return out
