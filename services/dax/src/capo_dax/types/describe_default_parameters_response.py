"""Generated from Smithy shape ``com.amazonaws.dax#DescribeDefaultParametersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dax.types.parameter_list
    import capo_dax.types.string


class DescribeDefaultParametersResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_dax.types.string.String"]
    """<p>Provides an identifier to allow retrieval of paginated results.</p>"""
    parameters: NotRequired["capo_dax.types.parameter_list.ParameterList"]
    """<p>A list of parameters. Each element in the list represents one parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDefaultParametersResponse:
    out: DescribeDefaultParametersResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Parameters") is not None:
        import capo_dax.types.parameter_list

        out["parameters"] = capo_dax.types.parameter_list._deserialize_aws_json_1_1(
            data["Parameters"]
        )
    return out
