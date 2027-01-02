"""Generated from Smithy shape ``com.amazonaws.devopsguru#DescribeServiceIntegrationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.service_integration_config


class DescribeServiceIntegrationResponse(TypedDict, closed=True):
    service_integration: NotRequired[
        "capo_devops_guru.types.service_integration_config.ServiceIntegrationConfig"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeServiceIntegrationResponse:
    out: DescribeServiceIntegrationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ServiceIntegration") is not None:
        import capo_devops_guru.types.service_integration_config

        out["service_integration"] = (
            capo_devops_guru.types.service_integration_config._deserialize_json(
                data["ServiceIntegration"]
            )
        )
    return out
