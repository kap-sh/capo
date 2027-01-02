"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#RuleThreshold``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError, SerializationError
from capo_cloudwatchomni.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.pass_label_list


class RuleThresholdMinScoreMember(TypedDict, closed=True):
    minScore: "float"


class RuleThresholdMaxScoreMember(TypedDict, closed=True):
    maxScore: "float"


class RuleThresholdPassLabelsMember(TypedDict, closed=True):
    passLabels: "capo_cloudwatchomni.types.pass_label_list.PassLabelList"


RuleThreshold: TypeAlias = (
    RuleThresholdMinScoreMember
    | RuleThresholdMaxScoreMember
    | RuleThresholdPassLabelsMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RuleThreshold) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RuleThreshold: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "minScore" in value:
        return {"minScore": value["minScore"]}
    elif "maxScore" in value:
        return {"maxScore": value["maxScore"]}
    elif "passLabels" in value:
        import capo_cloudwatchomni.types.pass_label_list

        return {
            "passLabels": capo_cloudwatchomni.types.pass_label_list._serialize_cbor(
                value["passLabels"]
            )
        }
    else:
        raise SerializationError("RuleThreshold: no variant present")


def _deserialize_cbor(data: dict) -> RuleThreshold:
    if data.get("minScore") is not None:
        return {"minScore": float(data["minScore"])}
    elif data.get("maxScore") is not None:
        return {"maxScore": float(data["maxScore"])}
    elif data.get("passLabels") is not None:
        import capo_cloudwatchomni.types.pass_label_list

        return {
            "passLabels": capo_cloudwatchomni.types.pass_label_list._deserialize_cbor(
                data["passLabels"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("RuleThreshold: no recognized variant key")


def _redact_sensitive(value: RuleThreshold) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "passLabels" in value:
        import capo_cloudwatchomni.types.pass_label_list

        out["passLabels"] = capo_cloudwatchomni.types.pass_label_list._redact_sensitive(
            value["passLabels"]
        )
    return out
