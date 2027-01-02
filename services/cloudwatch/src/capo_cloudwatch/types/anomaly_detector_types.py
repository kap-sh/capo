"""Generated from Smithy shape ``com.amazonaws.cloudwatch#AnomalyDetectorTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch.types.anomaly_detector_type

AnomalyDetectorTypes: TypeAlias = list[
    "capo_cloudwatch.types.anomaly_detector_type.AnomalyDetectorType"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AnomalyDetectorTypes) -> list:
    import capo_cloudwatch.types.anomaly_detector_type

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch.types.anomaly_detector_type._serialize_aws_json_1_0(item)
        )
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: AnomalyDetectorTypes, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudwatch.types.anomaly_detector_type

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudwatch.types.anomaly_detector_type._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: AnomalyDetectorTypes, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudwatch.types.anomaly_detector_type

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudwatch.types.anomaly_detector_type._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AnomalyDetectorTypes) -> list:
    import capo_cloudwatch.types.anomaly_detector_type

    out: list = []
    for item in value:
        out.append(capo_cloudwatch.types.anomaly_detector_type._serialize_cbor(item))
    return out
