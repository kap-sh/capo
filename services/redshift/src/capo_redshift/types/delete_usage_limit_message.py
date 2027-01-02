"""Generated from Smithy shape ``com.amazonaws.redshift#DeleteUsageLimitMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string


class DeleteUsageLimitMessage(TypedDict, closed=True):
    usage_limit_id: NotRequired["capo_redshift.types.string.String"]
    """<p>The identifier of the usage limit to delete.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteUsageLimitMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "usage_limit_id" in value:
        pairs.append((f"{key_prefix}UsageLimitId", str(value["usage_limit_id"])))
