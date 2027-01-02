"""Generated from Smithy shape ``com.amazonaws.dynamodb#DescribeImportOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_dynamodb.errors import DeserializationError

if TYPE_CHECKING:
    import capo_dynamodb.types.import_table_description


class DescribeImportOutput(TypedDict, closed=True):
    import_table_description: (
        "capo_dynamodb.types.import_table_description.ImportTableDescription"
    )
    """<p> Represents the properties of the table created for the import, and parameters of the import. The import parameters include import status, how many items were processed, and how many errors were encountered. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeImportOutput:
    out: DescribeImportOutput = {}  # type: ignore[typeddict-item]
    if data.get("ImportTableDescription") is not None:
        import capo_dynamodb.types.import_table_description

        out["import_table_description"] = (
            capo_dynamodb.types.import_table_description._deserialize_aws_json_1_0(
                data["ImportTableDescription"]
            )
        )
    else:
        raise DeserializationError(
            "DescribeImportOutput.import_table_description required"
        )
    return out
