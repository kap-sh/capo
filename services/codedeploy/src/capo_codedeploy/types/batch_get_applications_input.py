"""Generated from Smithy shape ``com.amazonaws.codedeploy#BatchGetApplicationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.applications_list


class BatchGetApplicationsInput(TypedDict, closed=True):
    application_names: "capo_codedeploy.types.applications_list.ApplicationsList"
    """<p>A list of application names separated by spaces. The maximum number of application names you can specify is 100.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetApplicationsInput) -> dict:
    out: dict = {}
    import capo_codedeploy.types.applications_list

    out["applicationNames"] = (
        capo_codedeploy.types.applications_list._serialize_aws_json_1_1(
            value["application_names"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchGetApplicationsInput) -> dict:
    out: dict = {}
    import capo_codedeploy.types.applications_list

    out["applicationNames"] = capo_codedeploy.types.applications_list._serialize_cbor(
        value["application_names"]
    )
    return out
