"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#DatabaseConfigDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.string


class DatabaseConfigDetail(TypedDict, closed=True):
    secret_name: NotRequired["capo_migrationhubstrategy.types.string.String"]
    """<p> AWS Secrets Manager key that holds the credentials that you use to connect to a database. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DatabaseConfigDetail:
    out: DatabaseConfigDetail = {}  # type: ignore[typeddict-item]
    if data.get("secretName") is not None:
        out["secret_name"] = data["secretName"]
    return out
