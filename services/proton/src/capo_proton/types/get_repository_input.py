"""Generated from Smithy shape ``com.amazonaws.proton#GetRepositoryInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_proton.types.repository_name
    import capo_proton.types.repository_provider


class GetRepositoryInput(TypedDict, closed=True):
    provider: "capo_proton.types.repository_provider.RepositoryProvider"
    """<p>The repository provider.</p>"""
    name: "capo_proton.types.repository_name.RepositoryName"
    """<p>The repository name, for example <code>myrepos/myrepo</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetRepositoryInput) -> dict:
    out: dict = {}
    out["provider"] = value["provider"]
    out["name"] = value["name"]
    return out
