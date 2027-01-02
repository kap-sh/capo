"""Generated from Smithy shape ``com.amazonaws.dynamodb#DescribeExportOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.export_description


class DescribeExportOutput(TypedDict, closed=True):
    export_description: NotRequired[
        "capo_dynamodb.types.export_description.ExportDescription"
    ]
    """<p>Represents the properties of the export.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeExportOutput:
    out: DescribeExportOutput = {}  # type: ignore[typeddict-item]
    if data.get("ExportDescription") is not None:
        import capo_dynamodb.types.export_description

        out["export_description"] = (
            capo_dynamodb.types.export_description._deserialize_aws_json_1_0(
                data["ExportDescription"]
            )
        )
    return out
