"""Generated from Smithy shape ``com.amazonaws.shield#DescribeAttackStatisticsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_shield.errors import DeserializationError

if TYPE_CHECKING:
    import capo_shield.types.attack_statistics_data_list
    import capo_shield.types.time_range


class DescribeAttackStatisticsResponse(TypedDict, closed=True):
    time_range: "capo_shield.types.time_range.TimeRange"
    """<p>The time range of the attack.</p>"""
    data_items: "capo_shield.types.attack_statistics_data_list.AttackStatisticsDataList"
    """<p>The data that describes the attacks detected during the time period.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeAttackStatisticsResponse:
    out: DescribeAttackStatisticsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TimeRange") is not None:
        import capo_shield.types.time_range

        out["time_range"] = capo_shield.types.time_range._deserialize_aws_json_1_1(
            data["TimeRange"]
        )
    else:
        raise DeserializationError(
            "DescribeAttackStatisticsResponse.time_range required"
        )
    if data.get("DataItems") is not None:
        import capo_shield.types.attack_statistics_data_list

        out["data_items"] = (
            capo_shield.types.attack_statistics_data_list._deserialize_aws_json_1_1(
                data["DataItems"]
            )
        )
    else:
        out["data_items"] = []
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeAttackStatisticsResponse:
    out: DescribeAttackStatisticsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TimeRange") is not None:
        import capo_shield.types.time_range

        out["time_range"] = capo_shield.types.time_range._deserialize_cbor(
            data["TimeRange"]
        )
    else:
        raise DeserializationError(
            "DescribeAttackStatisticsResponse.time_range required"
        )
    if data.get("DataItems") is not None:
        import capo_shield.types.attack_statistics_data_list

        out["data_items"] = (
            capo_shield.types.attack_statistics_data_list._deserialize_cbor(
                data["DataItems"]
            )
        )
    else:
        out["data_items"] = []
    return out
