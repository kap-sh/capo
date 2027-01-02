"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#DescribeMappedResourceConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.mapped_resource_configuration_list
    import capo_kinesis_video.types.next_token


class DescribeMappedResourceConfigurationOutput(TypedDict, closed=True):
    mapped_resource_configuration_list: NotRequired[
        "capo_kinesis_video.types.mapped_resource_configuration_list.MappedResourceConfigurationList"
    ]
    """<p>A structure that encapsulates, or contains, the media storage configuration properties.</p>"""
    next_token: NotRequired["capo_kinesis_video.types.next_token.NextToken"]
    """<p>The token that was used in the <code>NextToken</code>request to fetch the next set of results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeMappedResourceConfigurationOutput:
    out: DescribeMappedResourceConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("MappedResourceConfigurationList") is not None:
        import capo_kinesis_video.types.mapped_resource_configuration_list

        out["mapped_resource_configuration_list"] = (
            capo_kinesis_video.types.mapped_resource_configuration_list._deserialize_json(
                data["MappedResourceConfigurationList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
