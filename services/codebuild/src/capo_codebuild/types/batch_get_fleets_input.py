"""Generated from Smithy shape ``com.amazonaws.codebuild#BatchGetFleetsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.fleet_names


class BatchGetFleetsInput(TypedDict, closed=True):
    names: "capo_codebuild.types.fleet_names.FleetNames"
    """<p>The names or ARNs of the compute fleets.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetFleetsInput) -> dict:
    out: dict = {}
    import capo_codebuild.types.fleet_names

    out["names"] = capo_codebuild.types.fleet_names._serialize_aws_json_1_1(
        value["names"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchGetFleetsInput) -> dict:
    out: dict = {}
    import capo_codebuild.types.fleet_names

    out["names"] = capo_codebuild.types.fleet_names._serialize_cbor(value["names"])
    return out
