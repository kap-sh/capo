"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#DescribeTagsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.configuration_tag_set
    import capo_application_discovery_service.types.next_token


class DescribeTagsResponse(TypedDict, closed=True):
    tags: NotRequired[
        "capo_application_discovery_service.types.configuration_tag_set.ConfigurationTagSet"
    ]
    """<p>Depending on the input, this is a list of configuration items tagged with a specific tag, or a list of tags for a specific configuration item.</p>"""
    next_token: NotRequired[
        "capo_application_discovery_service.types.next_token.NextToken"
    ]
    """<p>The call returns a token. Use this token to get the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeTagsResponse:
    out: DescribeTagsResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_application_discovery_service.types.configuration_tag_set

        out["tags"] = (
            capo_application_discovery_service.types.configuration_tag_set._deserialize_aws_json_1_1(
                data["tags"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
