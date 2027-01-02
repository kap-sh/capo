"""Generated from Smithy shape ``com.amazonaws.codedeploy#GetApplicationRevisionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.application_name
    import capo_codedeploy.types.revision_location


class GetApplicationRevisionInput(TypedDict, closed=True):
    application_name: "capo_codedeploy.types.application_name.ApplicationName"
    """<p>The name of the application that corresponds to the revision.</p>"""
    revision: "capo_codedeploy.types.revision_location.RevisionLocation"
    """<p>Information about the application revision to get, including type and location.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetApplicationRevisionInput) -> dict:
    out: dict = {}
    out["applicationName"] = value["application_name"]
    import capo_codedeploy.types.revision_location

    out["revision"] = capo_codedeploy.types.revision_location._serialize_aws_json_1_1(
        value["revision"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetApplicationRevisionInput) -> dict:
    out: dict = {}
    out["applicationName"] = value["application_name"]
    import capo_codedeploy.types.revision_location

    out["revision"] = capo_codedeploy.types.revision_location._serialize_cbor(
        value["revision"]
    )
    return out
