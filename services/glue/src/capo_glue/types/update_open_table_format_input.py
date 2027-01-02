"""Generated from Smithy shape ``com.amazonaws.glue#UpdateOpenTableFormatInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.update_iceberg_input


class UpdateOpenTableFormatInput(TypedDict, closed=True):
    update_iceberg_input: NotRequired[
        "capo_glue.types.update_iceberg_input.UpdateIcebergInput"
    ]
    """<p>Apache Iceberg-specific update parameters that define the table modifications to be applied, including schema changes, partition specifications, and table properties.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateOpenTableFormatInput) -> dict:
    out: dict = {}
    if "update_iceberg_input" in value:
        import capo_glue.types.update_iceberg_input

        out["UpdateIcebergInput"] = (
            capo_glue.types.update_iceberg_input._serialize_aws_json_1_1(
                value["update_iceberg_input"]
            )
        )
    return out
