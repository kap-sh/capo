"""Generated from Smithy shape ``com.amazonaws.cloudwatch#DeleteAlarmsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.alarm_names


class DeleteAlarmsInput(TypedDict, closed=True):
    alarm_names: NotRequired["capo_cloudwatch.types.alarm_names.AlarmNames"]
    """<p>The alarms to be deleted. Do not enclose the alarm names in quote marks.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteAlarmsInput) -> dict:
    out: dict = {}
    if "alarm_names" in value:
        import capo_cloudwatch.types.alarm_names

        out["AlarmNames"] = capo_cloudwatch.types.alarm_names._serialize_aws_json_1_0(
            value["alarm_names"]
        )
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteAlarmsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "alarm_names" in value:
        import capo_cloudwatch.types.alarm_names

        capo_cloudwatch.types.alarm_names._serialize_query(
            value["alarm_names"], pairs, f"{key_prefix}AlarmNames"
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteAlarmsInput) -> dict:
    out: dict = {}
    if "alarm_names" in value:
        import capo_cloudwatch.types.alarm_names

        out["AlarmNames"] = capo_cloudwatch.types.alarm_names._serialize_cbor(
            value["alarm_names"]
        )
    return out
