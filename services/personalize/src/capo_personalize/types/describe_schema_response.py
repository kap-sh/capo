"""Generated from Smithy shape ``com.amazonaws.personalize#DescribeSchemaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.dataset_schema


class DescribeSchemaResponse(TypedDict, closed=True):
    schema: NotRequired["capo_personalize.types.dataset_schema.DatasetSchema"]
    """<p>The requested schema.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeSchemaResponse:
    out: DescribeSchemaResponse = {}  # type: ignore[typeddict-item]
    if data.get("schema") is not None:
        import capo_personalize.types.dataset_schema

        out["schema"] = capo_personalize.types.dataset_schema._deserialize_aws_json_1_1(
            data["schema"]
        )
    return out
