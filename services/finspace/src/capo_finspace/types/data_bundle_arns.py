"""Generated from Smithy shape ``com.amazonaws.finspace#DataBundleArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace.types.data_bundle_arn

DataBundleArns: TypeAlias = list["capo_finspace.types.data_bundle_arn.DataBundleArn"]


# --- restJson1 ser/de ---
def _serialize_json(value: DataBundleArns) -> list:
    return list(value)
