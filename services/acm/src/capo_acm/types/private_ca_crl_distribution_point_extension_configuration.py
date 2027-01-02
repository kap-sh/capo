"""Generated from Smithy shape ``com.amazonaws.acm#PrivateCaCrlDistributionPointExtensionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm.types.private_ca_boolean


class PrivateCaCrlDistributionPointExtensionConfiguration(TypedDict, closed=True):
    omit_extension: "capo_acm.types.private_ca_boolean.PrivateCaBoolean"
    """When true, certificates the certificate authority issues leave out the CRL distribution point extension."""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: PrivateCaCrlDistributionPointExtensionConfiguration,
) -> dict:
    out: dict = {}
    out["OmitExtension"] = value["omit_extension"]
    return out
