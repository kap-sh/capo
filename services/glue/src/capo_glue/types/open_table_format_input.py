"""Generated from Smithy shape ``com.amazonaws.glue#OpenTableFormatInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.iceberg_input


class OpenTableFormatInput(TypedDict, closed=True):
    iceberg_input: NotRequired["capo_glue.types.iceberg_input.IcebergInput"]
    """<p>Specifies an <code>IcebergInput</code> structure that defines an Apache Iceberg metadata table.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OpenTableFormatInput) -> dict:
    out: dict = {}
    if "iceberg_input" in value:
        import capo_glue.types.iceberg_input

        out["IcebergInput"] = capo_glue.types.iceberg_input._serialize_aws_json_1_1(
            value["iceberg_input"]
        )
    return out
