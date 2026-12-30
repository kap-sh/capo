"""Generated from Smithy shape ``com.amazonaws.appstream#UpdateFleetResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.fleet


class UpdateFleetResult(TypedDict, closed=True):
    fleet: NotRequired["capo_appstream.types.fleet.Fleet"]
    """<p>Information about the fleet.</p>"""


# --- awsJson1_1 ser/de ---
def deserialize_aws_json_1_1(data: dict) -> UpdateFleetResult:
    out: UpdateFleetResult = {}  # type: ignore[typeddict-item]
    if data.get("Fleet") is not None:
        import capo_appstream.types.fleet

        out["fleet"] = capo_appstream.types.fleet.deserialize_aws_json_1_1(
            data["Fleet"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def deserialize_cbor(data: dict) -> UpdateFleetResult:
    out: UpdateFleetResult = {}  # type: ignore[typeddict-item]
    if data.get("Fleet") is not None:
        import capo_appstream.types.fleet

        out["fleet"] = capo_appstream.types.fleet.deserialize_cbor(data["Fleet"])
    return out
