"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#DataSource``."""

from typing_extensions import NotRequired, TypedDict


class DataSource(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>The name of the data source. For CloudWatch Logs sources, this corresponds to the <code>data_source_name</code> from the log event metadata. For third-party sources, this is either the configured <code>data_source_name</code> or defaults to the plugin name if not specified.</p>"""
    type: NotRequired["str"]
    """<p>The type of the data source. For CloudWatch Logs sources, this corresponds to the <code>data_source_type</code> from the log event metadata. For third-party sources, this field is empty.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataSource:
    out: DataSource = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
