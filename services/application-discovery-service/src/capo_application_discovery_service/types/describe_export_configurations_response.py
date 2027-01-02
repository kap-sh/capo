"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#DescribeExportConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.exports_info
    import capo_application_discovery_service.types.next_token


class DescribeExportConfigurationsResponse(TypedDict, closed=True):
    exports_info: NotRequired[
        "capo_application_discovery_service.types.exports_info.ExportsInfo"
    ]
    """<p></p>"""
    next_token: NotRequired[
        "capo_application_discovery_service.types.next_token.NextToken"
    ]
    """<p>The token from the previous call to describe-export-tasks.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeExportConfigurationsResponse:
    out: DescribeExportConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("exportsInfo") is not None:
        import capo_application_discovery_service.types.exports_info

        out["exports_info"] = (
            capo_application_discovery_service.types.exports_info._deserialize_aws_json_1_1(
                data["exportsInfo"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
