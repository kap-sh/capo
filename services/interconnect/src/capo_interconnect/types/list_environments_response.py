"""Generated from Smithy shape ``com.amazonaws.interconnect#ListEnvironmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_interconnect.types.environment_list


class ListEnvironmentsResponse(TypedDict, closed=True):
    environments: "capo_interconnect.types.environment_list.EnvironmentList"
    """<p>The list of matching <a>Environment</a> objects.</p>"""
    next_token: NotRequired["str"]
    """<p>A pagination token for use in subsequent calls to fetch the next page of results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListEnvironmentsResponse:
    out: ListEnvironmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("environments") is not None:
        import capo_interconnect.types.environment_list

        out["environments"] = (
            capo_interconnect.types.environment_list._deserialize_aws_json_1_0(
                data["environments"]
            )
        )
    else:
        out["environments"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListEnvironmentsResponse:
    out: ListEnvironmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("environments") is not None:
        import capo_interconnect.types.environment_list

        out["environments"] = (
            capo_interconnect.types.environment_list._deserialize_cbor(
                data["environments"]
            )
        )
    else:
        out["environments"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
