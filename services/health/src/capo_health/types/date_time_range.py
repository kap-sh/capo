"""Generated from Smithy shape ``com.amazonaws.health#DateTimeRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_health.types.timestamp

DateTimeRange = TypedDict(
    "DateTimeRange",
    {
        "from": NotRequired["capo_health.types.timestamp.timestamp"],
        "to": NotRequired["capo_health.types.timestamp.timestamp"],
    },
    closed=True,
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DateTimeRange) -> dict:
    out: dict = {}
    if "from" in value:
        import capo_health.types.timestamp

        out["from"] = capo_health.types.timestamp._serialize_aws_json_1_1(value["from"])
    if "to" in value:
        import capo_health.types.timestamp

        out["to"] = capo_health.types.timestamp._serialize_aws_json_1_1(value["to"])
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DateTimeRange) -> dict:
    out: dict = {}
    if "from" in value:
        import capo_health.types.timestamp

        out["from"] = capo_health.types.timestamp._serialize_cbor(value["from"])
    if "to" in value:
        import capo_health.types.timestamp

        out["to"] = capo_health.types.timestamp._serialize_cbor(value["to"])
    return out
