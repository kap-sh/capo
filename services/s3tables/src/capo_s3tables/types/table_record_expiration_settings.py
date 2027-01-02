"""Generated from Smithy shape ``com.amazonaws.s3tables#TableRecordExpirationSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.positive_integer


class TableRecordExpirationSettings(TypedDict, closed=True):
    days: NotRequired["capo_s3tables.types.positive_integer.PositiveInteger"]
    """<p>If you enable record expiration for a table, you can specify the number of days to retain your table records. For example, to retain your table records for one year, set this value to <code>365</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TableRecordExpirationSettings) -> dict:
    out: dict = {}
    if "days" in value:
        out["days"] = value["days"]
    return out


def _deserialize_json(data: dict) -> TableRecordExpirationSettings:
    out: TableRecordExpirationSettings = {}  # type: ignore[typeddict-item]
    if data.get("days") is not None:
        out["days"] = data["days"]
    return out
