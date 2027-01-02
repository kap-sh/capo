"""Generated from Smithy shape ``com.amazonaws.securityhub#CspmProviderDetail``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_securityhub.errors import DeserializationError
from capo_securityhub.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_securityhub.types.azure_detail
    import capo_securityhub.types.gcp_detail


class CspmProviderDetailAzureMember(TypedDict, closed=True):
    Azure: "capo_securityhub.types.azure_detail.AzureDetail"


class CspmProviderDetailGCPMember(TypedDict, closed=True):
    GCP: "capo_securityhub.types.gcp_detail.GcpDetail"


CspmProviderDetail: TypeAlias = (
    CspmProviderDetailAzureMember | CspmProviderDetailGCPMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CspmProviderDetail:
    if data.get("Azure") is not None:
        import capo_securityhub.types.azure_detail

        return {
            "Azure": capo_securityhub.types.azure_detail._deserialize_json(
                data["Azure"]
            )
        }
    elif data.get("GCP") is not None:
        import capo_securityhub.types.gcp_detail

        return {"GCP": capo_securityhub.types.gcp_detail._deserialize_json(data["GCP"])}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("CspmProviderDetail: no recognized variant key")
