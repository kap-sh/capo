"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ExportableLicenseFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.exportable_license_field

ExportableLicenseFields: TypeAlias = list[
    "capo_compute_optimizer.types.exportable_license_field.ExportableLicenseField"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ExportableLicenseFields) -> list:
    import capo_compute_optimizer.types.exportable_license_field

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer.types.exportable_license_field.serialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ExportableLicenseFields) -> list:
    import capo_compute_optimizer.types.exportable_license_field

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer.types.exportable_license_field.serialize_cbor(item)
        )
    return out
