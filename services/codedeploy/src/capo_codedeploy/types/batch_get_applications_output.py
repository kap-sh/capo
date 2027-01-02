"""Generated from Smithy shape ``com.amazonaws.codedeploy#BatchGetApplicationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.applications_info_list


class BatchGetApplicationsOutput(TypedDict, closed=True):
    applications_info: NotRequired[
        "capo_codedeploy.types.applications_info_list.ApplicationsInfoList"
    ]
    """<p>Information about the applications.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetApplicationsOutput:
    out: BatchGetApplicationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("applicationsInfo") is not None:
        import capo_codedeploy.types.applications_info_list

        out["applications_info"] = (
            capo_codedeploy.types.applications_info_list._deserialize_aws_json_1_1(
                data["applicationsInfo"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> BatchGetApplicationsOutput:
    out: BatchGetApplicationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("applicationsInfo") is not None:
        import capo_codedeploy.types.applications_info_list

        out["applications_info"] = (
            capo_codedeploy.types.applications_info_list._deserialize_cbor(
                data["applicationsInfo"]
            )
        )
    return out
