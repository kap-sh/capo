"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ResourceServerScopeDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.description


class ResourceServerScopeDetails(TypedDict, closed=True):
    long_description: NotRequired["capo_sso_admin.types.description.Description"]
    """<p>The description of an access scope for a resource server.</p>"""
    detailed_title: NotRequired["capo_sso_admin.types.description.Description"]
    """<p>The title of an access scope for a resource server.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourceServerScopeDetails:
    out: ResourceServerScopeDetails = {}  # type: ignore[typeddict-item]
    if data.get("LongDescription") is not None:
        out["long_description"] = data["LongDescription"]
    if data.get("DetailedTitle") is not None:
        out["detailed_title"] = data["DetailedTitle"]
    return out
