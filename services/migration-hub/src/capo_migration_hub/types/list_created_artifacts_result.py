"""Generated from Smithy shape ``com.amazonaws.migrationhub#ListCreatedArtifactsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migration_hub.types.created_artifact_list
    import capo_migration_hub.types.token


class ListCreatedArtifactsResult(TypedDict, closed=True):
    next_token: NotRequired["capo_migration_hub.types.token.Token"]
    """<p>If there are more created artifacts than the max result, return the next token to be passed to the next call as a bookmark of where to start from.</p>"""
    created_artifact_list: NotRequired[
        "capo_migration_hub.types.created_artifact_list.CreatedArtifactList"
    ]
    """<p>List of created artifacts up to the maximum number of results specified in the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCreatedArtifactsResult:
    out: ListCreatedArtifactsResult = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("CreatedArtifactList") is not None:
        import capo_migration_hub.types.created_artifact_list

        out["created_artifact_list"] = (
            capo_migration_hub.types.created_artifact_list._deserialize_aws_json_1_1(
                data["CreatedArtifactList"]
            )
        )
    return out
