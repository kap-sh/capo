"""Generated from Smithy shape ``com.amazonaws.devicefarm#ListArtifactsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.artifacts
    import capo_device_farm.types.pagination_token


class ListArtifactsResult(TypedDict, closed=True):
    artifacts: NotRequired["capo_device_farm.types.artifacts.Artifacts"]
    """<p>Information about the artifacts.</p>"""
    next_token: NotRequired["capo_device_farm.types.pagination_token.PaginationToken"]
    """<p>If the number of items that are returned is significantly large, this is an identifier that is also returned. It can be used in a subsequent call to this operation to return the next set of items in the list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListArtifactsResult:
    out: ListArtifactsResult = {}  # type: ignore[typeddict-item]
    if data.get("artifacts") is not None:
        import capo_device_farm.types.artifacts

        out["artifacts"] = capo_device_farm.types.artifacts._deserialize_aws_json_1_1(
            data["artifacts"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
