"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#FrameworkFilters``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_catalog.errors import SerializationError
from capo_marketplace_catalog.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.ami_security_filters
    import capo_marketplace_catalog.types.container_security_filters


class FrameworkFiltersAMISecurityFiltersMember(TypedDict, closed=True):
    AMISecurityFilters: (
        "capo_marketplace_catalog.types.ami_security_filters.AMISecurityFilters"
    )


class FrameworkFiltersContainerSecurityFiltersMember(TypedDict, closed=True):
    ContainerSecurityFilters: "capo_marketplace_catalog.types.container_security_filters.ContainerSecurityFilters"


FrameworkFilters: TypeAlias = (
    FrameworkFiltersAMISecurityFiltersMember
    | FrameworkFiltersContainerSecurityFiltersMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: FrameworkFilters) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"FrameworkFilters: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "AMISecurityFilters" in value:
        import capo_marketplace_catalog.types.ami_security_filters

        return {
            "AMISecurityFilters": capo_marketplace_catalog.types.ami_security_filters._serialize_json(
                value["AMISecurityFilters"]
            )
        }
    elif "ContainerSecurityFilters" in value:
        import capo_marketplace_catalog.types.container_security_filters

        return {
            "ContainerSecurityFilters": capo_marketplace_catalog.types.container_security_filters._serialize_json(
                value["ContainerSecurityFilters"]
            )
        }
    else:
        raise SerializationError("FrameworkFilters: no variant present")
