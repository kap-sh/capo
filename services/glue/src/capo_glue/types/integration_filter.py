"""Generated from Smithy shape ``com.amazonaws.glue#IntegrationFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.integration_filter_values
    import capo_glue.types.string128


class IntegrationFilter(TypedDict, closed=True):
    name: NotRequired["capo_glue.types.string128.String128"]
    """<p>The name of the filter.</p>"""
    values: NotRequired[
        "capo_glue.types.integration_filter_values.IntegrationFilterValues"
    ]
    """<p>A list of filter values.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IntegrationFilter) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "values" in value:
        import capo_glue.types.integration_filter_values

        out["Values"] = (
            capo_glue.types.integration_filter_values._serialize_aws_json_1_1(
                value["values"]
            )
        )
    return out
