"""Generated from Smithy shape ``com.amazonaws.emrserverless#JobDriver``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_emr_serverless.errors import DeserializationError, SerializationError
from capo_emr_serverless.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_emr_serverless.types.hive
    import capo_emr_serverless.types.spark_submit


class JobDriverSparkSubmitMember(TypedDict, closed=True):
    sparkSubmit: "capo_emr_serverless.types.spark_submit.SparkSubmit"


class JobDriverHiveMember(TypedDict, closed=True):
    hive: "capo_emr_serverless.types.hive.Hive"


JobDriver: TypeAlias = (
    JobDriverSparkSubmitMember | JobDriverHiveMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: JobDriver) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"JobDriver: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "sparkSubmit" in value:
        import capo_emr_serverless.types.spark_submit

        return {
            "sparkSubmit": capo_emr_serverless.types.spark_submit._serialize_json(
                value["sparkSubmit"]
            )
        }
    elif "hive" in value:
        import capo_emr_serverless.types.hive

        return {"hive": capo_emr_serverless.types.hive._serialize_json(value["hive"])}
    else:
        raise SerializationError("JobDriver: no variant present")


def _deserialize_json(data: dict) -> JobDriver:
    if data.get("sparkSubmit") is not None:
        import capo_emr_serverless.types.spark_submit

        return {
            "sparkSubmit": capo_emr_serverless.types.spark_submit._deserialize_json(
                data["sparkSubmit"]
            )
        }
    elif data.get("hive") is not None:
        import capo_emr_serverless.types.hive

        return {"hive": capo_emr_serverless.types.hive._deserialize_json(data["hive"])}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("JobDriver: no recognized variant key")


def _redact_sensitive(value: JobDriver) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sparkSubmit" in value:
        import capo_emr_serverless.types.spark_submit

        out["sparkSubmit"] = capo_emr_serverless.types.spark_submit._redact_sensitive(
            value["sparkSubmit"]
        )
    if "hive" in value:
        import capo_emr_serverless.types.hive

        out["hive"] = capo_emr_serverless.types.hive._redact_sensitive(value["hive"])
    return out
