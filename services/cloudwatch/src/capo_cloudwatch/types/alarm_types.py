"""Generated from Smithy shape ``com.amazonaws.cloudwatch#AlarmTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch.types.alarm_type

AlarmTypes: TypeAlias = list["capo_cloudwatch.types.alarm_type.AlarmType"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AlarmTypes) -> list:
    import capo_cloudwatch.types.alarm_type

    out: list = []
    for item in value:
        out.append(capo_cloudwatch.types.alarm_type._serialize_aws_json_1_0(item))
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: AlarmTypes, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudwatch.types.alarm_type

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudwatch.types.alarm_type._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: AlarmTypes, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudwatch.types.alarm_type

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudwatch.types.alarm_type._serialize_query(item, pairs, f"{prefix}.{n}")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AlarmTypes) -> list:
    import capo_cloudwatch.types.alarm_type

    out: list = []
    for item in value:
        out.append(capo_cloudwatch.types.alarm_type._serialize_cbor(item))
    return out
