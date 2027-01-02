"""Generated from Smithy shape ``com.amazonaws.cloudwatch#EvaluationCriteria``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cloudwatch._protocol.xml import Element
from capo_cloudwatch.errors import DeserializationError, SerializationError
from capo_cloudwatch.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudwatch.types.alarm_prom_ql_criteria


class EvaluationCriteriaPromQLCriteriaMember(TypedDict, closed=True):
    PromQLCriteria: "capo_cloudwatch.types.alarm_prom_ql_criteria.AlarmPromQLCriteria"


EvaluationCriteria: TypeAlias = (
    EvaluationCriteriaPromQLCriteriaMember | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EvaluationCriteria) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EvaluationCriteria: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "PromQLCriteria" in value:
        import capo_cloudwatch.types.alarm_prom_ql_criteria

        return {
            "PromQLCriteria": capo_cloudwatch.types.alarm_prom_ql_criteria._serialize_aws_json_1_0(
                value["PromQLCriteria"]
            )
        }
    else:
        raise SerializationError("EvaluationCriteria: no variant present")


def _deserialize_aws_json_1_0(data: dict) -> EvaluationCriteria:
    if data.get("PromQLCriteria") is not None:
        import capo_cloudwatch.types.alarm_prom_ql_criteria

        return {
            "PromQLCriteria": capo_cloudwatch.types.alarm_prom_ql_criteria._deserialize_aws_json_1_0(
                data["PromQLCriteria"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("EvaluationCriteria: no recognized variant key")


# --- awsQuery ser/de ---
def _serialize_query(
    value: EvaluationCriteria, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if "$unknown" in value:
        raise SerializationError(
            f"EvaluationCriteria: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "PromQLCriteria" in value:
        import capo_cloudwatch.types.alarm_prom_ql_criteria

        capo_cloudwatch.types.alarm_prom_ql_criteria._serialize_query(
            value["PromQLCriteria"], pairs, f"{prefix}.PromQLCriteria"
        )
    else:
        raise SerializationError("EvaluationCriteria: no variant present")


def _deserialize_query(el: Element) -> EvaluationCriteria:
    for child in el:
        if child.tag == "PromQLCriteria":
            import capo_cloudwatch.types.alarm_prom_ql_criteria

            return {
                "PromQLCriteria": capo_cloudwatch.types.alarm_prom_ql_criteria._deserialize_query(
                    child
                )
            }
        else:
            return {"$unknown": {"name": child.tag}}
    raise DeserializationError("EvaluationCriteria: no recognized variant element")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EvaluationCriteria) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EvaluationCriteria: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "PromQLCriteria" in value:
        import capo_cloudwatch.types.alarm_prom_ql_criteria

        return {
            "PromQLCriteria": capo_cloudwatch.types.alarm_prom_ql_criteria._serialize_cbor(
                value["PromQLCriteria"]
            )
        }
    else:
        raise SerializationError("EvaluationCriteria: no variant present")


def _deserialize_cbor(data: dict) -> EvaluationCriteria:
    if data.get("PromQLCriteria") is not None:
        import capo_cloudwatch.types.alarm_prom_ql_criteria

        return {
            "PromQLCriteria": capo_cloudwatch.types.alarm_prom_ql_criteria._deserialize_cbor(
                data["PromQLCriteria"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("EvaluationCriteria: no recognized variant key")
