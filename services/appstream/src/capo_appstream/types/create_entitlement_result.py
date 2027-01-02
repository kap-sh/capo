"""Generated from Smithy shape ``com.amazonaws.appstream#CreateEntitlementResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.entitlement


class CreateEntitlementResult(TypedDict, closed=True):
    entitlement: NotRequired["capo_appstream.types.entitlement.Entitlement"]
    """<p>The entitlement.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateEntitlementResult:
    out: CreateEntitlementResult = {}  # type: ignore[typeddict-item]
    if data.get("Entitlement") is not None:
        import capo_appstream.types.entitlement

        out["entitlement"] = capo_appstream.types.entitlement._deserialize_aws_json_1_1(
            data["Entitlement"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateEntitlementResult:
    out: CreateEntitlementResult = {}  # type: ignore[typeddict-item]
    if data.get("Entitlement") is not None:
        import capo_appstream.types.entitlement

        out["entitlement"] = capo_appstream.types.entitlement._deserialize_cbor(
            data["Entitlement"]
        )
    return out
