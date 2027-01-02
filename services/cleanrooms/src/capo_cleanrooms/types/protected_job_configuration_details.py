"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedJobConfigurationDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError
from capo_cleanrooms.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cleanrooms.types.protected_job_direct_analysis_configuration_details


class ProtectedJobConfigurationDetailsDirectAnalysisConfigurationDetailsMember(
    TypedDict, closed=True
):
    directAnalysisConfigurationDetails: "capo_cleanrooms.types.protected_job_direct_analysis_configuration_details.ProtectedJobDirectAnalysisConfigurationDetails"


ProtectedJobConfigurationDetails: TypeAlias = (
    ProtectedJobConfigurationDetailsDirectAnalysisConfigurationDetailsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProtectedJobConfigurationDetails:
    if data.get("directAnalysisConfigurationDetails") is not None:
        import capo_cleanrooms.types.protected_job_direct_analysis_configuration_details

        return {
            "directAnalysisConfigurationDetails": capo_cleanrooms.types.protected_job_direct_analysis_configuration_details._deserialize_json(
                data["directAnalysisConfigurationDetails"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ProtectedJobConfigurationDetails: no recognized variant key"
        )
