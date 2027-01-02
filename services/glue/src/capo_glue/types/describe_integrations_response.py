"""Generated from Smithy shape ``com.amazonaws.glue#DescribeIntegrationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.integrations_list
    import capo_glue.types.string128


class DescribeIntegrationsResponse(TypedDict, closed=True):
    integrations: NotRequired["capo_glue.types.integrations_list.IntegrationsList"]
    """<p>A list of zero-ETL integrations.</p>"""
    marker: NotRequired["capo_glue.types.string128.String128"]
    """<p>A value that indicates the starting point for the next set of response records in a subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeIntegrationsResponse:
    out: DescribeIntegrationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Integrations") is not None:
        import capo_glue.types.integrations_list

        out["integrations"] = (
            capo_glue.types.integrations_list._deserialize_aws_json_1_1(
                data["Integrations"]
            )
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
