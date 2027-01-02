"""Generated from Smithy shape ``com.amazonaws.codebuild#BatchGetFleetsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.fleet_names
    import capo_codebuild.types.fleets


class BatchGetFleetsOutput(TypedDict, closed=True):
    fleets: NotRequired["capo_codebuild.types.fleets.Fleets"]
    """<p>Information about the requested compute fleets.</p>"""
    fleets_not_found: NotRequired["capo_codebuild.types.fleet_names.FleetNames"]
    """<p>The names of compute fleets for which information could not be found.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetFleetsOutput:
    out: BatchGetFleetsOutput = {}  # type: ignore[typeddict-item]
    if data.get("fleets") is not None:
        import capo_codebuild.types.fleets

        out["fleets"] = capo_codebuild.types.fleets._deserialize_aws_json_1_1(
            data["fleets"]
        )
    if data.get("fleetsNotFound") is not None:
        import capo_codebuild.types.fleet_names

        out["fleets_not_found"] = (
            capo_codebuild.types.fleet_names._deserialize_aws_json_1_1(
                data["fleetsNotFound"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> BatchGetFleetsOutput:
    out: BatchGetFleetsOutput = {}  # type: ignore[typeddict-item]
    if data.get("fleets") is not None:
        import capo_codebuild.types.fleets

        out["fleets"] = capo_codebuild.types.fleets._deserialize_cbor(data["fleets"])
    if data.get("fleetsNotFound") is not None:
        import capo_codebuild.types.fleet_names

        out["fleets_not_found"] = capo_codebuild.types.fleet_names._deserialize_cbor(
            data["fleetsNotFound"]
        )
    return out
