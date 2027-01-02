"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#DescribeContinuousExportsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.continuous_export_descriptions
    import capo_application_discovery_service.types.next_token


class DescribeContinuousExportsResponse(TypedDict, closed=True):
    descriptions: NotRequired[
        "capo_application_discovery_service.types.continuous_export_descriptions.ContinuousExportDescriptions"
    ]
    """<p>A list of continuous export descriptions.</p>"""
    next_token: NotRequired[
        "capo_application_discovery_service.types.next_token.NextToken"
    ]
    """<p>The token from the previous call to <code>DescribeExportTasks</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeContinuousExportsResponse:
    out: DescribeContinuousExportsResponse = {}  # type: ignore[typeddict-item]
    if data.get("descriptions") is not None:
        import capo_application_discovery_service.types.continuous_export_descriptions

        out["descriptions"] = (
            capo_application_discovery_service.types.continuous_export_descriptions._deserialize_aws_json_1_1(
                data["descriptions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
