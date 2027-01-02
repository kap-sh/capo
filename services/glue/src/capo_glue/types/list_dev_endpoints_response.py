"""Generated from Smithy shape ``com.amazonaws.glue#ListDevEndpointsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.dev_endpoint_name_list
    import capo_glue.types.generic_string


class ListDevEndpointsResponse(TypedDict, closed=True):
    dev_endpoint_names: NotRequired[
        "capo_glue.types.dev_endpoint_name_list.DevEndpointNameList"
    ]
    """<p>The names of all the <code>DevEndpoint</code>s in the account, or the <code>DevEndpoint</code>s with the specified tags.</p>"""
    next_token: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>A continuation token, if the returned list does not contain the last metric available.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDevEndpointsResponse:
    out: ListDevEndpointsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DevEndpointNames") is not None:
        import capo_glue.types.dev_endpoint_name_list

        out["dev_endpoint_names"] = (
            capo_glue.types.dev_endpoint_name_list._deserialize_aws_json_1_1(
                data["DevEndpointNames"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
