"""Generated from Smithy shape ``com.amazonaws.glue#ListIntegrationResourcePropertiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.integration_integer
    import capo_glue.types.integration_resource_property_filter_list
    import capo_glue.types.string4096


class ListIntegrationResourcePropertiesRequest(TypedDict, closed=True):
    marker: NotRequired["capo_glue.types.string4096.String4096"]
    """<p>This is the pagination token for next page, initial value is <code>null</code>.</p>"""
    filters: NotRequired[
        "capo_glue.types.integration_resource_property_filter_list.IntegrationResourcePropertyFilterList"
    ]
    """<p>A list of filters, supported filter Key is <code>SourceArn</code> and <code>TargetArn</code>.</p>"""
    max_records: NotRequired["capo_glue.types.integration_integer.IntegrationInteger"]
    """<p>This is total number of items to be evaluated.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListIntegrationResourcePropertiesRequest) -> dict:
    out: dict = {}
    if "marker" in value:
        out["Marker"] = value["marker"]
    if "filters" in value:
        import capo_glue.types.integration_resource_property_filter_list

        out["Filters"] = (
            capo_glue.types.integration_resource_property_filter_list._serialize_aws_json_1_1(
                value["filters"]
            )
        )
    if "max_records" in value:
        out["MaxRecords"] = value["max_records"]
    return out
