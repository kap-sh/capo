"""Generated from Smithy shape ``com.amazonaws.eks#EksAnywhereSubscriptionLicenseType``."""

from typing import Literal, TypeAlias, cast

EksAnywhereSubscriptionLicenseType: TypeAlias = Literal["Cluster",]


# --- restJson1 ser/de ---
def _serialize_json(value: EksAnywhereSubscriptionLicenseType) -> str:
    return value


def _deserialize_json(data: str) -> EksAnywhereSubscriptionLicenseType:
    return cast(EksAnywhereSubscriptionLicenseType, data)
