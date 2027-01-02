"""Generated from Smithy shape ``com.amazonaws.sns#ListPlatformApplicationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sns.types.string


class ListPlatformApplicationsInput(TypedDict, closed=True):
    next_token: NotRequired["capo_sns.types.string.String"]
    """<p> <code>NextToken</code> string is used when calling <code>ListPlatformApplications</code> action to retrieve additional records that are available after the first page results.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListPlatformApplicationsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
