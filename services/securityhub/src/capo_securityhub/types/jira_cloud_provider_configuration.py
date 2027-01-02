"""Generated from Smithy shape ``com.amazonaws.securityhub#JiraCloudProviderConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class JiraCloudProviderConfiguration(TypedDict, closed=True):
    project_key: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The project key for a JiraCloud instance.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: JiraCloudProviderConfiguration) -> dict:
    out: dict = {}
    if "project_key" in value:
        out["ProjectKey"] = value["project_key"]
    return out
