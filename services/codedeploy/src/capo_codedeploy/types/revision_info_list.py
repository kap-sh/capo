"""Generated from Smithy shape ``com.amazonaws.codedeploy#RevisionInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codedeploy.types.revision_info

RevisionInfoList: TypeAlias = list["capo_codedeploy.types.revision_info.RevisionInfo"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RevisionInfoList:
    import capo_codedeploy.types.revision_info

    out: RevisionInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codedeploy.types.revision_info._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RevisionInfoList:
    import capo_codedeploy.types.revision_info

    out: RevisionInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codedeploy.types.revision_info._deserialize_cbor(item))
    return out
