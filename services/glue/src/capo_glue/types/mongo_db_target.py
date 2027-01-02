"""Generated from Smithy shape ``com.amazonaws.glue#MongoDBTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.connection_name
    import capo_glue.types.nullable_boolean
    import capo_glue.types.path


class MongoDBTarget(TypedDict, closed=True):
    connection_name: NotRequired["capo_glue.types.connection_name.ConnectionName"]
    """<p>The name of the connection to use to connect to the Amazon DocumentDB or MongoDB target.</p>"""
    path: NotRequired["capo_glue.types.path.Path"]
    """<p>The path of the Amazon DocumentDB or MongoDB target (database/collection).</p>"""
    scan_all: NotRequired["capo_glue.types.nullable_boolean.NullableBoolean"]
    """<p>Indicates whether to scan all the records, or to sample rows from the table. Scanning all the records can take a long time when the table is not a high throughput table.</p> <p>A value of <code>true</code> means to scan all records, while a value of <code>false</code> means to sample the records. If no value is specified, the value defaults to <code>true</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MongoDBTarget) -> dict:
    out: dict = {}
    if "connection_name" in value:
        out["ConnectionName"] = value["connection_name"]
    if "path" in value:
        out["Path"] = value["path"]
    if "scan_all" in value:
        out["ScanAll"] = value["scan_all"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> MongoDBTarget:
    out: MongoDBTarget = {}  # type: ignore[typeddict-item]
    if data.get("ConnectionName") is not None:
        out["connection_name"] = data["ConnectionName"]
    if data.get("Path") is not None:
        out["path"] = data["Path"]
    if data.get("ScanAll") is not None:
        out["scan_all"] = data["ScanAll"]
    return out
