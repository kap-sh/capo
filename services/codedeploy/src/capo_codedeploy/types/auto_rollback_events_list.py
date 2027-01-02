"""Generated from Smithy shape ``com.amazonaws.codedeploy#AutoRollbackEventsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codedeploy.types.auto_rollback_event

AutoRollbackEventsList: TypeAlias = list[
    "capo_codedeploy.types.auto_rollback_event.AutoRollbackEvent"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AutoRollbackEventsList) -> list:
    import capo_codedeploy.types.auto_rollback_event

    out: list = []
    for item in value:
        out.append(
            capo_codedeploy.types.auto_rollback_event._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> AutoRollbackEventsList:
    import capo_codedeploy.types.auto_rollback_event

    out: AutoRollbackEventsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codedeploy.types.auto_rollback_event._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AutoRollbackEventsList) -> list:
    import capo_codedeploy.types.auto_rollback_event

    out: list = []
    for item in value:
        out.append(capo_codedeploy.types.auto_rollback_event._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> AutoRollbackEventsList:
    import capo_codedeploy.types.auto_rollback_event

    out: AutoRollbackEventsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codedeploy.types.auto_rollback_event._deserialize_cbor(item))
    return out
