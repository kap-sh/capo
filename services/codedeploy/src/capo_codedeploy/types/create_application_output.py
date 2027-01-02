"""Generated from Smithy shape ``com.amazonaws.codedeploy#CreateApplicationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.application_id


class CreateApplicationOutput(TypedDict, closed=True):
    application_id: NotRequired["capo_codedeploy.types.application_id.ApplicationId"]
    """<p>A unique application ID.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateApplicationOutput:
    out: CreateApplicationOutput = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateApplicationOutput:
    out: CreateApplicationOutput = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    return out
