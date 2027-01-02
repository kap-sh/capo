"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#DescribeMappedResourceConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.mapped_resource_configuration_list_limit
    import capo_kinesis_video.types.next_token
    import capo_kinesis_video.types.resource_arn
    import capo_kinesis_video.types.stream_name


class DescribeMappedResourceConfigurationInput(TypedDict, closed=True):
    stream_name: NotRequired["capo_kinesis_video.types.stream_name.StreamName"]
    """<p>The name of the stream.</p>"""
    stream_arn: NotRequired["capo_kinesis_video.types.resource_arn.ResourceARN"]
    """<p>The Amazon Resource Name (ARN) of the stream.</p>"""
    max_results: NotRequired[
        "capo_kinesis_video.types.mapped_resource_configuration_list_limit.MappedResourceConfigurationListLimit"
    ]
    """<p>The maximum number of results to return in the response.</p>"""
    next_token: NotRequired["capo_kinesis_video.types.next_token.NextToken"]
    """<p>The token to provide in your next request, to get another batch of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeMappedResourceConfigurationInput) -> dict:
    out: dict = {}
    if "stream_name" in value:
        out["StreamName"] = value["stream_name"]
    if "stream_arn" in value:
        out["StreamARN"] = value["stream_arn"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
