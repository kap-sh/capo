"""Generated from Smithy shape ``com.amazonaws.codecommit#GetRepositoryInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.repository_name


class GetRepositoryInput(TypedDict, closed=True):
    repository_name: "capo_codecommit.types.repository_name.RepositoryName"
    """<p>The name of the repository to get information about.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetRepositoryInput) -> dict:
    out: dict = {}
    out["repositoryName"] = value["repository_name"]
    return out
