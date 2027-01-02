"""Generated from Smithy shape ``com.amazonaws.cloudwatch#AnomalyDetectorIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch.types.anomaly_detector_id

AnomalyDetectorIds: TypeAlias = list[
    "capo_cloudwatch.types.anomaly_detector_id.AnomalyDetectorId"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AnomalyDetectorIds) -> list:
    return list(value)


# --- awsQuery ser/de ---
def _serialize_query(
    value: AnomalyDetectorIds, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: AnomalyDetectorIds, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AnomalyDetectorIds) -> list:
    return list(value)
