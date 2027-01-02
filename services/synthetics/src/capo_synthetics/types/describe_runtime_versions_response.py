"""Generated from Smithy shape ``com.amazonaws.synthetics#DescribeRuntimeVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.runtime_version_list
    import capo_synthetics.types.token


class DescribeRuntimeVersionsResponse(TypedDict, closed=True):
    runtime_versions: NotRequired[
        "capo_synthetics.types.runtime_version_list.RuntimeVersionList"
    ]
    """<p>An array of objects that display the details about each Synthetics canary runtime version.</p>"""
    next_token: NotRequired["capo_synthetics.types.token.Token"]
    """<p>A token that indicates that there is more data available. You can use this token in a subsequent <code>DescribeRuntimeVersions</code> operation to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeRuntimeVersionsResponse:
    out: DescribeRuntimeVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("RuntimeVersions") is not None:
        import capo_synthetics.types.runtime_version_list

        out["runtime_versions"] = (
            capo_synthetics.types.runtime_version_list._deserialize_json(
                data["RuntimeVersions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
