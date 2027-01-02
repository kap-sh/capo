"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#IdentityCenterConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.identity_center_cross_region_configuration
    import capo_cloudwatchomni.types.identity_center_instance_arn


class IdentityCenterConfiguration(TypedDict, closed=True):
    identity_center_instance_arn: NotRequired[
        "capo_cloudwatchomni.types.identity_center_instance_arn.IdentityCenterInstanceArn"
    ]
    """Identity Center instance ARN"""
    cross_region_configuration: NotRequired[
        "capo_cloudwatchomni.types.identity_center_cross_region_configuration.IdentityCenterCrossRegionConfiguration"
    ]
    """Cross-Region Identity Center access for Spaces in this domain."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IdentityCenterConfiguration) -> dict:
    out: dict = {}
    if "identity_center_instance_arn" in value:
        out["identityCenterInstanceArn"] = value["identity_center_instance_arn"]
    if "cross_region_configuration" in value:
        import capo_cloudwatchomni.types.identity_center_cross_region_configuration

        out["crossRegionConfiguration"] = (
            capo_cloudwatchomni.types.identity_center_cross_region_configuration._serialize_cbor(
                value["cross_region_configuration"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> IdentityCenterConfiguration:
    out: IdentityCenterConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("identityCenterInstanceArn") is not None:
        out["identity_center_instance_arn"] = data["identityCenterInstanceArn"]
    if data.get("crossRegionConfiguration") is not None:
        import capo_cloudwatchomni.types.identity_center_cross_region_configuration

        out["cross_region_configuration"] = (
            capo_cloudwatchomni.types.identity_center_cross_region_configuration._deserialize_cbor(
                data["crossRegionConfiguration"]
            )
        )
    return out
